import tensorflow as tf
import os
import numpy as np
import socket
import re
import PIL.Image
import instructor
import openai
import base64
import time
import sys
from typing import List, Literal, Optional
from pydantic import BaseModel, Field, field_validator, model_validator
from google import genai
from dotenv import load_dotenv

os.environ["PYTHONWARNINGS"] = "ignore"
_old_getaddrinfo = socket.getaddrinfo
def new_getaddrinfo(*args, **kwargs):
    responses = _old_getaddrinfo(*args, **kwargs)
    return [r for r in responses if r[0] == socket.AF_INET]
socket.getaddrinfo = new_getaddrinfo

# 1. Setup
load_dotenv()
# Ollama
OLLAMA_BASE_URL = "http://localhost:11434/v1"
client = openai.OpenAI(base_url=OLLAMA_BASE_URL, api_key="ollama")
instructor_client = instructor.from_openai(client, mode=instructor.Mode.JSON)
OLLM_MODEL = "qwen2.5:3b" # gemma2:2b # qwen2.5:3b

# Gemini
# api_key = os.getenv("GRAPHRAG_API_KEY")
# client = genai.Client(api_key=api_key)
# openai_gemini_client = openai.OpenAI(
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
#     api_key=api_key
# )
# instructor_client = instructor.from_openai(openai_gemini_client, mode=instructor.Mode.JSON)
# LLM_MODEL = "gemini-2.5-flash"

# THE ONTOLOGY (The Logic Contract)
class RelationshipTriple(BaseModel):
    source_entity: Optional[str] = Field(default="Unknown_Source")
    predicate_action: Optional[str] = Field(default="connected_to")
    target_entity: Optional[str] = Field(default="Unknown_Target")
    
    @model_validator(mode='before')
    @classmethod
    def normalize_keys(cls, data):
        if isinstance(data, dict):
            src = data.pop("Source Entity", None) or data.pop("Source_Entity", None) or data.pop("source_entity", None)
            if src: data["source_entity"] = str(src)
            
            pred = data.pop("Predicate/Action", None) or data.pop("predicate_action", None) or data.pop("Predicate", None)
            if pred: data["predicate_action"] = str(pred)
            
            tgt = data.pop("Target Entity", None) or data.pop("Target_Entity", None) or data.pop("target_entity", None)
            if tgt: data["target_entity"] = str(tgt)
        
        return data
    
class OntologyEntity(BaseModel):    
    name: str = Field(
        description="The exact technical identifier of the module."
    )
    
    category: Optional[str] = Field(
        default= "UNKNOWN_CATEGORY"
    )
    
    description: Optional[str] = Field(
        default="No explicit technical description provided"
    )
    
    logic_rules: List[str] = Field(
        default_factory=list
    )
    
    relationships: List[RelationshipTriple] = Field(
        default_factory=list
    )
    
    @model_validator(mode='before')
    @classmethod
    def salvage_and_flatten_llm_data(cls, data):
        if isinstance(data, dict):
            
            # Mines data buried under meta-schema loops
            def deep_search(d, target_key):
                if d is None: return None
                if isinstance(d, dict):
                    if target_key in d and d[target_key] is not None:
                        return d[target_key]
                    for k, v in d.items():
                        res = deep_search(v, target_key)
                        if res is not None: return res
                elif isinstance(d, list):
                    for item in d:
                        res = deep_search(item, target_key)
                        if res is not None: return res
                return None
            
            # LLM omitted the top-level 'name' key but wrote it deep inside schema definitions
            if "name" not in data or data["name"] is None:
                mined_name = deep_search(data, "name")
                if mined_name:
                    print(f"Deep_Miner isolated buried token data: '{mined_name}'")
                    data = {
                        "name": str(mined_name),
                        "category": str(deep_search(data, "category") or "UTILITY_TOOL"),
                        "description": str(deep_search(data, "description") or "Extracted firmware asset module."),
                        "logic_rules": deep_search(data, "logic_rules") or [],
                        "relationship": deep_search(data, "relationship") or []
                    }
            
            # Catch stray custom tracking arrays and fold them into logic_rules
            extra_rules = []
            for custom_key in ["operational_requirements", "operational_constraints", "requirements", "constraints"]:
                val = data.pop(custom_key, None)
                if isinstance(val, list):
                    extra_rules.extend([str(i) for i in val if i])
                elif isinstance(val, str) and val.strip():
                    extra_rules.append(val)
            
            current_rules = data.get("logic_rules") or []
            if isinstance(current_rules, list):
                data["logic_rules"] = current_rules + extra_rules
            elif isinstance(current_rules, str):
                data["logic_rules"] = [current_rules] + extra_rules

            # UNBOX RELATIONSHIP DICTIONARY SHAPES: Convert nested dictionary objects into list templates
            rels = data.get("relationships")
            if isinstance(rels, dict):
                src_data = rels.get("Source_Entity") or rels.get("Source Entity")
                tgt_data = rels.get("Target_Entity") or rels.get("Target Entity")
                pred_data = rels.get("Predicate/Action") or rels.get("predicate_action") or "interacts_with"
                
                def extract_text(item, default):
                    if isinstance(item, dict):
                        return item.get("details") or item.get("description") or default
                    return str(item) if item else default
                
                data["relationships"] = [{
                    "source_entity": extract_text(src_data, "System Utility"),
                    "predicate_action": extract_text(pred_data, "accesses/modifies"),
                    "target_entity": extract_text(tgt_data, "Target Peripherals")
                }]
                
        return data
    
    @field_validator('category', 'description', mode='before')
    @classmethod
    def handle_explicit_null_strings(cls, v):
        if v is None or str(v).strip() == "" or str(v).lower() in ["none", "null", "undefined"] :
            return "UNKNOWN_OR_BLANK"
        return str(v)
    
    @field_validator('logic_rules', mode='before')
    @classmethod
    def handle_logic_rules_variations(cls, v):
        if v is None:
            return []
        
        # LLM outputs a raw text string instead of an array template
        if isinstance(v, str): return [] if v.lower() in ["none", "null", ""] else [v]            
        if isinstance(v, list):
            flattened_rules = []
            for item in v:
                if isinstance(item, dict):
                    src  = item.get("Source_Entity") or item.get("source_entity") or "Component"
                    pred = item.get("Predicate/Action") or item.get("predicate_action") or "stipulates"
                    tgt  = item.get("Target_Entity") or item.get("target_entity") or "State"
                    
                    flattened_rules.append(f"{src} -> {pred} -> {tgt}")
                elif item is not None:
                    flattened_rules.append(str(item))
            return flattened_rules
        
        return v
    
    @field_validator('relationships', mode='before')
    @classmethod
    def handle_explicit_null_lists(cls, v):
        if v is None or isinstance(v, str):
            return []
        return v

class OntologyKnowledgeBase(BaseModel):
    """The structured output format for our Logic Layer."""
    entities: List[OntologyEntity] = Field(default_factory=list)
    
    @field_validator('entities', mode='before')
    @classmethod
    def clean_unbox_entities(cls, v):
        # Handle cases where the LLM nests the array inside another dictionary key
        if isinstance(v, dict):
            print(f"Unboxing data automatically")
            for key, val in v.items():
                if isinstance(val, list):
                    v = val
                    break
            else:
                return []
        
        # Handle cases where the LLM outputs raw strings instead of objects
        if isinstance(v, list):
            cleaned_list = []
            for item in v:
                if isinstance(item, str):
                    cleaned_list.append({
                        "name": str(item),
                        "category": "UNKNOWN_OR_LAZY_LLM",
                        "description": "The LLM isolated this technical token but failed to generate its structured metadata fields.",
                        "logic_rules": [],
                        "relationships": []
                    })
                elif isinstance(item, dict):
                    cleaned_list.append(item)
            return cleaned_list
        
        return v


# LOGIC LAYER: ONTOLOGY PRE-PROCESSOR
def process_to_ontology(raw_text: str, source_name: str):
    """
    Turns messy manual text or image descriptions into 'Ontology-Pure' text.
    This is what makes your GraphRAG 'Professional Grade'.
    """
    print(f"Applying Ontology Rules to: {source_name}...")
    
    prompt = f"""
            You are a technical document analyzer parsing an NVIDIA firmware manual.
            Read the text below and extract every tool, utility command, and hardware component mentioned.
            
            Instructions:
            - Identify the component name and classify its operational category.
            - Write a detailed explanation of what it does based on the text.
            - List any specific operational requirements or execution constraints.
            - Map out how data flows or connects from this component to others.
            
            Text to process: {raw_text}
            """
    
    # for Gemini
    # structured_data = instructor_client.chat.completions.create(
    #     model=LLM_MODEL,
    #     response_model=OntologyKnowledgeBase,
    #     messages=[{"role": "user", "content": prompt}]     
    # )
    
    # for OLLAMA
    structured_data = instructor_client.chat.completions.create(
        model=OLLM_MODEL,
        response_model=OntologyKnowledgeBase,
        messages=[{"role": "user", "content": prompt}],
        extra_body={"keep_alive": "60m"} # for ollama
    )
    
    print("Structured extraction parsed completely!")
    
    # Save a clean, structured version for GraphRAG to index
    output_folder = "./projects/mft_manual/input"
    os.makedirs(output_folder, exist_ok=True)
    output_path = os.path.join(output_folder, f"ontology_{source_name}.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        if not structured_data.entities:
            print(f"Block contained no unique entities. Writing raw narrative text.")
            f.write(raw_text)
        else:    
            for entity in structured_data.entities:
                if entity.name.strip().lower() in ["undefined", "unknown_or_blank", ""]:
                    continue
                
                f.write(f"ENTITY: {entity.name} ({entity.category})\n")
                f.write(f"TECHNICAL DEFINITION: {entity.description}\n")
                f.write(f"RULES: {'; '.join(entity.logic_rules) if entity.logic_rules else 'None'}\n\n")
                
                rel_strings = []
                for r in entity.relationships:
                    src = r.source_entity if r.source_entity else entity.name
                    tgt = r.target_entity if r.target_entity else "unspecified"
                    pred = r.predicate_action if r.predicate_action else "links_to"
                    rel_strings.append(f"{src} -> {pred} -> {tgt}")
                
                f.write(f"CONNECTIONS: {', '.join(rel_strings) if rel_strings else 'None'}\n\n")
    
    print(f"Ontology-Pure file created: {output_path}")
    
def encoding_image_to_base64(img_path):
    with open(img_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode('utf-8')
    
def progress_bar(message, duration):
    print(f"{message}", end="")
    for _ in range(duration):
        time.sleep(1)
        print(".", end="")
        sys.stdout.flush()
    print(" Done!")

def describe_images(img_path):
    # for Gemini
    img = PIL.Image.open(img_path)
    # for gemma
    # img = encoding_image_to_base64(img_path)
    
    prompt = """
    Explain this technical diagram from a Nvidia Firmware Tools manual in detail. 
    Identify all Entities (services, systems, firmwares, general documents) and the 
    Relationships (arrows, flow, dependencies) between them.
    Write it as a technical report that a Knowledge Graph can index.
    Focus on how data flows between systems."
    """
    try:
        response = client.models.generate_content(
            model=OLLM_MODEL,
            contents=[prompt, img]
        )
        
        # response = client.chat.completions.create(
        #     model="llava",
        #     messages=[
        #         {
        #             "role":"user",
        #             "content":[{"type":"text", "text":prompt},
        #                        {
        #                            "type":"image_url",
        #                            "image_url":{
        #                                "url":f"data:image/png:base64,{img}"
        #                             }
        #                         },
        #             ],
        #         }
        #     ],
        #     extra_body={"keep_alive": 0}
        # )
        
        # for gemin
        description = response.text
        # for gemma
        # description = response.choices[0].message.content
        print("Analysis complete. Sending to Ontology Pre-processor...")
        
        base_name = os.path.basename(img_path).replace('.png', '').replace('.jpg','')
        process_to_ontology(description, base_name)
        
    except Exception as e:
        print(f"Vision Error: {e}")
    
def process_manual_file(file_path):
    
    if not os.path.exists(file_path):
        print(f"Error: File {file_path} not found.")
        return

    with open(file_path, "r") as f:
        content = f.read()
        
    # Split the manual into sections using markdown headers
    sections = re.split(r'(?== )|(?==## )', content)
    clean_sections = [s.strip() for s in sections if len(s.strip()) > 100]
    
    base_name = os.path.basename(file_path).replace('.md', '')
    print(f"Sliced manual into {len(clean_sections)} digestible technical blocks")
    
    intro_keywords = ["table of contents", "revision history", "copyright", "document conventions", "legal notices", "disclaimer"]
    core_technical_triggers = ["mst", "flint", "mlxconfig", "mlxlink", "device", "firware", "pci", "driver", "command", "utility"]
    
    output_folder = "./projects/mft_manual/input"
    os.makedirs(output_folder, exist_ok=True)
            
    for idx, chunk in enumerate(clean_sections):
        print(f"\n Processing block {idx + 1}/{len(clean_sections)}")
        
        chunk_source_name = f"{base_name}_part_{idx + 1}"        
        output_path = os.path.join(output_folder, f"ontology_{chunk_source_name}.txt")
        
        chunk_lower = chunk.lower()
        has_intro_markers = any(word in chunk_lower for word in intro_keywords)
        has_tech_markers = any(word in chunk_lower for word in core_technical_triggers)
        
        if has_intro_markers or not has_tech_markers:
            print(f"Block {idx + 1} identified as introduction or non-technical contents")            
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(chunk)
            continue
        
        try:
            process_to_ontology(chunk, chunk_source_name)
            time.sleep(1)            
        except Exception as chunk_error:
            print(f"Skipped block {idx + 1} due to parsing error: {chunk_error}")
            continue
    



# --- TEST IT OUT ---
if __name__ == "__main__":
    mode = input("Select Mode: [1] Process New Image, [2] Process Manual Text:")
    if mode == "1":
        describe_images("./projects/mft_manual/input/img_desc/mft_schema_of_operation.png")  
    elif mode == "2":
        process_manual_file("./projects/mft_manual/input/txt_desc/nvidia_mft_parsed_manual.md")      
        