import os
import re
import json
import numpy as np
import subprocess
import socket
import openai
import pandas as pd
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
LOCAL_MODEL = "qwen2.5:3b"

MODULE_MAP_PATH = "./dataset/training_dataset/module_map.json" 
    
def get_ai_expertise(actual_query, project_root="./projects/mft_manual"):
    print("Consulting the Local Expert Brain...")
    
    # first step fast keyward router
    module_map_path = "./dataset/training_dataset/module_map.json"
    if os.path.exists(module_map_path):
        try:
            with open(module_map_path, "r", encoding="utf-8") as f:
                module_map = json.load(f)
            
            query_lower = str(actual_query).lower()
            for module_id, keywords in module_map.items():
                for kw in keywords:
                    pattern = r'\b' + re.escape(kw.lower()) + r'\b'
                    if re.search(pattern, query_lower):
                        print(f"[Fast Router] Keyword match '{kw}' -> Mode: '{module_id}'")
                        print(f"Return Value from get_ai_expertise: This is a '{module_id}' query (95.0% confidence)")
                        return module_id, 0.95
        except Exception as e:
            print(f"Fast Router Warning: {e}")
    
    # second step subprocess fallback
    trainai_venv_python = "./.trainai_venv/bin/python"
    
    if not os.path.exists(trainai_venv_python):
        print("Warning: .trainai_venv not found. Falling back to GENERAL mode.")
        return "GENERAL", 0.0
    
    try:
        cmd = [trainai_venv_python, "sjoh_predict_intent_ai.py", str(actual_query), project_root]
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.stderr:
            print(f"--- Predict Intent Debug Logs ---\n{result.stderr.strip()}\n---------------------------------")
        
        output = json.loads(result.stdout.strip())
        predicted_module = output.get("module", "GENERAL")
        confidence = output.get("confidence", 0.0)
        
        print(f"Return Value from get_ai_expertise: This is a '{predicted_module}' query ({confidence*100:.1f}% confidence)")      
        return predicted_module, confidence
    except Exception as e:
        print(f"Expert Brain Error: {e}")
        return "GENERAL", 0.0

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
    
    Rules:
    - 'LOCAL': Specific commands (e.g., mlxconfig, lspci), CLI flags, parameters, specific order numbers, product names, or exact technical settings.
    - 'GLOBAL': High-level overviews, general system summaries, overall architecture, or broad thematic questions.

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
        
        # Instead of defaulting to GLOBAL when "LOCAL" isn't present,
        # search for "GLOBAL" explicitly and default everything else to "LOCAL"
        return "GLOBAL" if "GLOBAL" in decision and "LOCAL" not in decision else "LOCAL"
    except Exception as e:
        print(f"Routing Error: {e}. Defaulting to LOCAL.")
        return "LOCAL"
    
def dynamic_parquet_lookup(actual_query, project_root):
    """
    Generic fallback: Dynamically resolves the entities.parquet path based on the active project directory.
    """
    parquet_path = os.path.join(project_root, "output", "entities.parquet")
    
    if not os.path.exists(parquet_path):
        print(f"Parquet file doesn't exist at {parquet_path}")
        return None
    
    try:
        df = pd.read_parquet(parquet_path)
        
        safe_cols = [col for col in ['title', 'name', 'type', 'description'] if col in df.columns]
        if not safe_cols:
            safe_cols = [
                col for col in df.columns
                if not isinstance(df[col].iloc[0], (list, np.ndarray))
            ]
            
        df_text = df[safe_cols].copy()
        
        stop_words = {"what", "is", "the", "how", "to", "for", "where", "can", "find", "show", "get", "a", "an", "about", "details"}
        words = [
            w.strip("?.,!\"':;()")
            for w in actual_query.split()
            if w.lower() not in stop_words and len(w.strip("?.,!\"':;()")) > 2
        ]
        
        matches = []
        for word in words:
            string_cols = df_text.select_dtypes(include=['object', 'string']).columns
            mask = pd.Series(False, index=df_text.index)
            for col in string_cols:
                mask |= df_text[col].astype(str).str.contains(word, case=False, na=False)
                
            matched_rows = df_text[mask]
            if not matched_rows.empty:
                matches.append(matched_rows)
        
        if matches:
            combined = pd.concat(matches)
            
            dedup_target = 'title' if 'title' in combined.columns else ('name' if 'name' in combined.columns else safe_cols[0])
            combined = combined.drop_duplicates(subset=[dedup_target])
            
            return combined.head(3).to_dict(orient='records')
        
    except Exception as e:
        print(f"Dynamic fallback error: {e}")
        
    return None

def synthesize_fallback_answer(actual_query, entity_data):
    """
    Synthesizes a precise response using extracted Parquet entity data.
    """
    prompt = f"""
    You are an expert technical documentation assistant.
    Answer the user's question directly using ONLY the provided entity context from the system knowledge base.
    
    User Query: {actual_query}
    
    Retrieved Technical Entity Data:
    {entity_data}
    
    Instructions:
    1. You Must provide a clear, technical definition or explanation based on the entity data.
    2. It Must be direct and accurate.    
    """
    
    try:
        response = client.chat.completions.create(
            model=LOCAL_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.1
        )    
        
        return response.choices[0].message.content.strip()
    
    except Exception as e:
        return f"Error synthesizing fallback answer: {e}"       

def run_graphrag_query(user_query, project_root="./projects/mft_manual"):
    target_lang = "English"
        
    clean_query = re.sub(r'\s+', ' ', user_query).strip()
    parts = clean_query.split(" ", 1)
    prefix = parts[0].lower() if len(parts) > 1 else ""
    
    lang_map = {
        "1": "Korean",
        "2": "Japanese",
        "3": "Chinese"
    }
    
    if prefix in lang_map and len(parts) > 1:
        target_lang = lang_map[prefix]
        original_request = parts[1].strip()
        print(f"Detect {target_lang} and Translating user query to English...")
        actual_query = translate_text(original_request, "English")
    else:
        actual_query = clean_query
        
    print(f"English Query: {actual_query}")
    
    # If confident, refine the query to help GraphRAG
    module, confidence = get_ai_expertise(actual_query, project_root)
    if module != "GENERAL" and confidence > 0.6:
        print(f"Expert Opinion: This is a {module} issue ({confidence*100:.1f}% confidence)")
        final_query = f"Regarding the {module} : {actual_query}"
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
        "--root", project_root, 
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
            print("Graphrag internal extraction failed. Activating direct parquet fallback")
            
            fallback_data = dynamic_parquet_lookup(actual_query, project_root)
            
            if fallback_data:
                print(f"Success: Recovered matching entity record(s) from Parquet")
                direct_answer = synthesize_fallback_answer(actual_query, fallback_data)
                
                final_answer_text = f"{direct_answer}\n\n[Source: Parquet Direct Lookup]"
                print("\nAssistant Response from Parquet Direct Lookup:\n")
                
                if target_lang != "English":
                    final_output = translate_text(final_answer_text, target_lang)
                else:
                    final_output = final_answer_text
                    
                print(final_output)
                return 
            else:
                print(f"No matching entity keys found in Parquet. Falling back to General LLM Knowledge")
            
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
    print("=== GraphRAG Multi-Project Assistant ===")
    print("Select Project Directory:")
    print("[1] MFT Manual   (./projects/mft_manual)")
    print("[2] GPU Orders   (./projects/gpu_orders)")
    
    project_choice = input("Enter choice [1 or 2]: ").strip()
    
    if project_choice == "2":
        selected_project = "./projects/gpu_orders"
    else:
        selected_project = "./projects/mft_manual"
        
    print(f"\nActive Project set to: {selected_project}")
    
    user_input = input("What can I help you with? [1]KOR [2]JPN [3]CHN, Default ENG ")
    if user_input:
        run_graphrag_query(user_input, project_root=selected_project)
        