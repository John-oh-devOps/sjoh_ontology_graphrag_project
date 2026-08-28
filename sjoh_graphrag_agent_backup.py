import tensorflow as tf
import json
import os
import numpy as np
import subprocess
import socket
import re
import PIL.Image
import instructor
import openai
import base64
import time
import sys
from typing import List, Optional
from pydantic import BaseModel, Field
# from google import genai
from dotenv import load_dotenv
from sklearn.preprocessing import LabelEncoder
from sklearn.utils import class_weight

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
instructor_client = instructor.from_openai(client)
LOCAL_MODEL = "gemma2:2b"

# Gemini
# api_key = os.getenv("GRAPHRAG_API_KEY")
# client = genai.Client(api_key=api_key)
# instructor_client = instructor.from_genai(client=client)

# AI learning
DATASET_PATH = "./dataset/training_dataset/pro_expert_trainDataSet.jsonl"
MODEL_SAVE_PATH = "./my_ai_model/my_ai_model.keras"
VOCAB_SIZE = 5000
MAX_SEQUENCE_LENGTH = 500
EMBEDDING_DIM = 64

try:
    if os.path.exists(MODEL_SAVE_PATH):
        EXPERT_MODEL = tf.keras.models.load_model(MODEL_SAVE_PATH)
        print("Expert Brain loaded successfully and ready for duty.")
    else:
        EXPERT_MODEL = None
        print("Warning: Model file not found. System will use 'GENERAL' mode.")
except Exception as e:
    EXPERT_MODEL = None
    print(f"Error during initial model load: {e}")    

# Create Training Dataset
def create_ai_dataset(input_folder, output_file, chunk_size=1500):
    dataset = []
    
    for filename in os.listdir(input_folder):
        if filename.endswith(".txt") or filename.endswith(".md"):
            with open(os.path.join(input_folder, filename), 'r', encoding='utf-8') as f:
                content = f.read()
                
                for i in range(0, len(content), chunk_size):
                    chunk = content[i : i + chunk_size]
                    
                    entry = {
                        "instruction" : f"Based on the {filename}, explain the technical procedures in this section.",
                        "context" : f"Manual: {filename} | Segment: {i//chunk_size}",
                        "response" : chunk.strip()
                    }
                    dataset.append(entry)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        for item in dataset:
            f.write(json.dumps(item) + '\n')
            
def load_data(path) :
    texts = []
    labels = []
    
    if not os.path.exists(path):
        print(f"Error: {path} not found.")
        return None, None
    
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            data = json.loads(line)
            combined_input = f"{data['instruction']} {data['context']}"
            texts.append(combined_input) # this input signal
            labels.append(data['response']) # this AI should know
            
    return np.array(texts), np.array(labels)

def build_and_train():
    print("Loading Dataset...")
    X_raw, Y_raw = load_data(DATASET_PATH)
    if X_raw is None: return
    
    X_train_list = X_raw.astype(str).tolist()
    
    print("Label Encoding Manual Categories...")
    module_map = {
        "BKD": ["booking", "bkd", "vessel closing", "s/i", "documentation"],
        "VSK": ["vessel schedule", "vsk", "vvd", "route", "vessel"],
        "SAR": ["sar", "invoice", "freight", "billing", "accounts"],
        "TRS": ["trs", "truck", "transport", "door move", "job order", "work order", "surcharge"],
        "MANIFEST": ["manifest", "customs", "declaration"]
    }
             
    module_labels = []
    for i in range(len(X_raw)):
        found_module = "GENERAL"
        search_text = (X_raw[i] + " " + Y_raw[i]).lower()
        for module_id, keywords in module_map.items():
            if any(k in search_text for k in keywords):
                found_module = module_id
                break
        module_labels.append(found_module)
        
    encoder = LabelEncoder()
    Y_train_encoded = encoder.fit_transform(module_labels)
    num_classes = len(encoder.classes_)
    print(f"Target categories reduced to {num_classes} Modules: {encoder.classes_}")
    print(f"Class Distribution: {dict(zip(encoder.classes_, np.bincount(Y_train_encoded)))}")
    if num_classes <= 1:
        print("Error: Only one class found! The AI can not learn without variety")
        return
    
    print(f"Balancing Dataset (Oversampling because the dataset is so small)")
    max_samples = np.max(np.bincount(Y_train_encoded))
    X_balanced, Y_balanced = [], []
    
    for i in range(num_classes):
        indices = np.where(Y_train_encoded == i)[0]
        multiplier = int(np.ceil(max_samples / len(indices)))
        
        for idx in indices:
            original_text = X_train_list[idx]
            augmented_text = f"User query about {encoder.classes_[i]}: {original_text}" 
                   
            X_balanced.extend([original_text, augmented_text] * (multiplier // 2 + 1))
            Y_balanced.extend([i, i] * (multiplier // 2 + 1))
        
    X_final = X_balanced[:max_samples * num_classes]
    Y_final = Y_balanced[:max_samples * num_classes]   
    
    print(f"New Balanced Training Size: {len(X_final)} samples total")    
    
    print("Building My Manual Vocabolary...")
    vectorize_layer = tf.keras.layers.TextVectorization(
        max_tokens=VOCAB_SIZE,
        output_mode='int',
        output_sequence_length=MAX_SEQUENCE_LENGTH
    )
    
    vectorize_layer.adapt(X_final)
    
    print("Construction Neural Network... The Magic happens")
    model = tf.keras.Sequential([        
        tf.keras.Input(shape=(1,), dtype=tf.string),
        vectorize_layer,
        tf.keras.layers.Embedding(VOCAB_SIZE, EMBEDDING_DIM, name="my_manual_embeddings"),
        tf.keras.layers.SpatialDropout1D(0.3),
        tf.keras.layers.GlobalAveragePooling1D(),
        tf.keras.layers.Dense(256, activation='relu'),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.Dropout(0.3),
        tf.keras.layers.Dense(num_classes, activation='softmax')
    ])
        
    optimizer = tf.keras.optimizers.Adam(learning_rate=0.001)
    
    model.compile(
        optimizer=optimizer,
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )
    
    # early_stop = tf.keras.callbacks.EarlyStopping(monitor='loss', patience=7, restore_best_weights=True)
    
    print(f"\n Starting Local Training on {len(X_final)} balanced samples...")
    X_train_tensor = tf.convert_to_tensor(X_final, dtype=tf.string)
    Y_train_tensor = tf.convert_to_tensor(Y_final, dtype=tf.int32)
    
    model.fit(
        X_train_tensor,
        Y_train_tensor,
        epochs=100,
        batch_size=32,
        shuffle=True,
        verbose=1
    )
    
    print(f"\n Saving Expert Model to: {MODEL_SAVE_PATH}")
    model.save(MODEL_SAVE_PATH)
    print("Training Complete! AI is born now")
    
def get_ai_expertise(actual_query):
    print("Consulting the Local Expert Brain...")
    
    if EXPERT_MODEL is None:
        return "GENERAL", 0.0
    
    try:
        input_data = np.array([str(actual_query)], dtype=object)
        # prediction = EXPERT_MODEL.predict([actual_query], verbose=0)
        prediction = EXPERT_MODEL.predict(input_data, verbose=0)
        class_idx = np.argmax(prediction[0])
        confidence = float(prediction[0][class_idx])
        expert_categories = ['BKD', 'GENERAL', 'SAR', 'TRS', 'VSK']
        predicted_module = expert_categories[class_idx]
        
        print(f"Return Value from get_ai_expertise: This is a '{predicted_module}' query ({confidence*100:.1f}% confidence)")      
        return predicted_module, confidence  
    except Exception as e:
        print(f"Expert Brain Error: {e}")
        return "GENERAL", 0.0

# THE ONTOLOGY (The Logic Contract)
class OntologyEntity(BaseModel):    
    name: str = Field(description="The formal name of the system or process.")
    category: str = Field(description="SYSTEM, PROCESS, DOCUMENT, ORGANIZATION, REGULATION, DEPARTMENT")
    description: str = Field(description="Detailed technical definition including rules, timeframes, and constraints mentioned in the text.")
    logic_rules: List[str] = Field(description="Specific 'if-then' rules or constraints (e.g., 'Block booking if 5 days past ETD')")
    relationships: List[str] = Field(description="Connections to other entities.")

class OntologyKnowledgeBase(BaseModel):
    """The structured output format for our Logic Layer."""
    entities: List[OntologyEntity]

# LOGIC LAYER: ONTOLOGY PRE-PROCESSOR
def process_to_ontology(raw_text: str, source_name: str):
    """
    Turns messy manual text or image descriptions into 'Ontology-Pure' text.
    This is what makes your GraphRAG 'Professional Grade'.
    """
    print(f"Applying Ontology Rules to: {source_name}...")
    
    prompt = f"""
            You are a Professional Logistics Systems Analyst. 
            Extract EVERY technical entity and business rule from the following text. 
            Do not summarize. If the text mentions specific ports (SGSIN), lanes (TPT), 
            or day-limits (5 days), include these in the description and logic_rules fields.

            Text: {raw_text}
            """
    
    structured_data = instructor_client.chat.completions.create(
        model=LOCAL_MODEL,
        response_model=OntologyKnowledgeBase,
        messages=[{"role": "user", "content": prompt}],
        extra_body={"keep_alive": "5m"}
    )
    
    # Save a clean, structured version for GraphRAG to index
    output_path = f"./input/ontology_{source_name}.txt"
    with open(output_path, "w") as f:
        for entity in structured_data.entities:
            f.write(f"ENTITY: {entity.name} ({entity.category})\n")
            f.write(f"TECHNICAL DEFINITION: {entity.description}\n")
            f.write(f"RULES: {'; '.join(entity.logic_rules)}\n\n")
            f.write(f"CONNECTIONS: {', '.join(entity.relationships)}\n\n")
    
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
    # img = PIL.Image.open(img_path)
    img = encoding_image_to_base64(img_path)
    
    prompt = """
    Explain this technical diagram from a shipping manual in detail. 
    Identify all Entities (systems, people, documents) and the 
    Relationships (arrows, flow, dependencies) between them.
    Write it as a technical report that a Knowledge Graph can index.
    Focus on how data flows between systems."
    """
    try:
        # response = client.models.generate_content(
        #     model='gemini-2.5-flash',
        #     contents=[prompt, img]
        # )
        
        response = client.chat.completions.create(
            model="llava",
            messages=[
                {
                    "role":"user",
                    "content":[{"type":"text", "text":prompt},
                               {
                                   "type":"image_url",
                                   "image_url":{
                                       "url":f"data:image/png:base64,{img}"
                                    }
                                },
                    ],
                }
            ],
            extra_body={"keep_alive": 0}
        )
        
        description = response.choices[0].message.content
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
    
    base_name = os.path.basename(file_path).replace('.md', '')
    process_to_ontology(content, base_name)
    
def translate_text(text: str, target_lang: str) -> str:
    """Helper to translate text using Gemini."""
    prompt = f"Translate the following text to {target_lang}. Maintain technical terms and professional tone: {text}"
    
    # response = client.models.generate_content(model='gemini-2.5-flash', contents=prompt)
    response = client.chat.completions.create(
        model=LOCAL_MODEL,
        messages=[{"role":"user", "content":prompt}]
    )
    
    # resVal = response.text.strip() # gemini response
    resVal = response.choices[0].message.content.strip()
    
    return resVal


def get_routing_decision(user_query):
    """
    Global or Local Search
    """
    system_prompt = """
    You are a Query Router for a Knowledge Graph. 
    Classify the user's question into one of two categories:
    
    - 'LOCAL': Use this for specific facts, people, projects, or dates.
    - 'GLOBAL': Use this for high-level summaries, themes, or broad 'big picture' questions.
    
    CRITICAL: If the question is about Geopolitics, News, or anything NOT related to
    shipping/booking processes, classify it as 'GLOBAL' so the agent can at least 
    try to find a thematic connection.
    
    Answer ONLY with the word 'LOCAL' or 'GLOBAL'.
    """
    
    try:
        # response = client.models.generate_content(
        #     model='gemini-2.5-flash',
        #     contents=f"{system_prompt}\n\nQuery: {user_query}"
        # )
        response = client.chat.completions.create(
            model=LOCAL_MODEL,
            messages=[{"role":"system", "content": system_prompt},
                      {"role":"user", "content":user_query}]
        )
        # decision = response.text.strip().upper()
        decision = response.choices[0].message.content.strip().upper()
        
        return "LOCAL" if "LOCAL" in decision else "GLOBAL"
    except Exception as e:
        print(f"Routing Error: {e}. Defaulting to LOCAL.")
        return "LOCAL"

def run_graphrag_query(user_query):
    target_lang = "English"
    actual_query = user_query
    
    if user_query.lower().startswith("kor "):
        target_lang = "Korean"
    elif user_query.lower().startswith("jpn "):
        target_lang = "Japanese"
    elif user_query.lower().startswith("chn "):
        target_lang = "Chinese"
    else:
        target_lang = "English"
    
    if target_lang != "English":            
        original_request = user_query[4:].strip()
        print(f"Detect {target_lang} and Translating user query to English...")
        actual_query = translate_text(original_request, "English")
    else:
        actual_query = user_query.strip()
        
    print(f"English Query: {actual_query}")
    
    # If confident, refine the query to help GraphRAG
    module, confidence = get_ai_expertise(actual_query)
    if module != "GENERAL" and confidence > 0.6:
        print(f"Expert Opinion: This is a {module} issue ({confidence*100:.1f}% confidence)")
        final_query = f"Regarding the {module} system/process: {actual_query}"
    else:
        print(f"Expert Opinion: General or low confidence ({confidence*100:.1f}% confidence)")
        final_query = actual_query
        
    # 1. Make the decision
    decision = get_routing_decision(final_query)
    method = "local" if "LOCAL" in decision else "global"
    
    print(f"Router Decision: Using {method.upper()} search for this query...")
    
    query = final_query

    # 2. Execute the CLI command automatically
    command = [
        "graphrag", "query", 
        "--root", ".", 
        "--method", method, 
        "--query", query,
        "--response-type",
        "A bulleted list with clear headings"
    ]
    
    try:
        result = subprocess.run(command, capture_output=True, text=True)
        
        negative_responses = [
            "i am sorry", 
            "i do not know",
            "i don't know", 
            "unable to answer",
            "does not contain",             
            "provided data does not contain",
            "not mentioned"
        ]
        
        init_answer = result.stdout.strip()
        
        # The Clean Answer without Data references
        # answer = re.sub(r'\[Data:.*?\]','',init_answer)
        answer = init_answer
        
        # Fallback response if can not find the answer
        is_empty = not answer
        is_negative = any(phrase in answer.lower() for phrase in negative_responses)
        if is_empty or is_negative:
            
            # fallback_resp = client.models.generate_content(
            #     model='gemini-2.5-flash',
            #     contents=f"The user asked about '{query}', but the internal documents don't have this information. Please answer the user's question using your general knowledge in short."
            # )
            fallback_resp = client.chat.completions.create(
                model=LOCAL_MODEL,
                messages=[{"role":"user", "content": f"The user asked about '{query}', but the internal documents don't have this information. Please answer the user's question using your general knowledge in short."}]
            )
            
            # response = fallback_resp.text
            response = fallback_resp.choices[0].message.content            
            
            print("\nAssistant Response from General Knowledge:\n")
            if target_lang != "English":
                final_output = translate_text(response, target_lang)
            else:
                final_output = response
        else:
            print("\n Assitant Response from GraphRAG:\n")
            if target_lang != "English":
                final_output = translate_text(answer, target_lang)
            else:
                final_output = answer
                
        print(final_output)
    except subprocess.TimeoutExpired:
        print("Error: The GraphRAG query took too long and was terminated.")


# --- TEST IT OUT ---
if __name__ == "__main__":
    mode = input("Select Mode: [1] Create Training Data Set, [2] Create AI, [3] Process New Image, [4] Process Manual Text, [5] Query the Graph:")
    if mode == "1":
        create_ai_dataset("./dataset/my_manuals", "./dataset/training_dataset/pro_expert_trainDataSet.jsonl")
    elif mode == "2":
        build_and_train()
    elif mode == "3":
        describe_images("./input/img_desc/1_2_RelationshipOfModule.png")  
    elif mode == "4":
        process_manual_file("./input/txt_desc/bookAndDocManual.md")      
    else:
        user_input = input("What can I help you? ")
        if user_input:
            run_graphrag_query(user_input)
        