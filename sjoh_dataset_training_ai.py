import tensorflow as tf
import json
import os
import numpy as np
import socket
import re
from dotenv import load_dotenv
from sklearn.preprocessing import LabelEncoder
from sklearn.utils import class_weight
from collections import Counter, defaultdict

os.environ["PYTHONWARNINGS"] = "ignore"
_old_getaddrinfo = socket.getaddrinfo
def new_getaddrinfo(*args, **kwargs):
    responses = _old_getaddrinfo(*args, **kwargs)
    return [r for r in responses if r[0] == socket.AF_INET]
socket.getaddrinfo = new_getaddrinfo

# 1. Setup
load_dotenv()

# AI learning
DATASET_PATH = "./dataset/training_dataset/pro_expert_trainDataSet.jsonl"
MODULE_MAP_PATH = "./dataset/training_dataset/module_map.json"
MODEL_SAVE_PATH = "./my_ai_model/my_ai_model.keras"
CLASSES_SAVE_PATH = "./my_ai_model/classes.npy"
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
          
            
def discover_and_group_categories(path, num_categories=4, words_per_category=6):
    if not os.path.exists(path):
        print(f"Error: Could not find file at {path}")
        return

    print("Scanning to evaluate word frequencies...")
    
    # Base set of common English words and template structural keywords to filter out
    stop_words = set([
        "the", "to", "and", "of", "in", "is", "for", "on", "with", "this", "a", "an",
        "based", "section", "manual", "explain", "technical", "procedures", "segment",
        "be", "are", "by", "from", "as", "at", "or", "it", "that", "your", "can", "using",
        "all", "not", "will", "if", "then", "but", "has", "have", "more", "file", "data",
        "which", "any", "been", "used", "see", "following", "information", "under",
        # Generic technical words causing class collapse:
        "device", "devices", "tool", "version", "added", "command", "type", "nvidia", 
        "description", "set", "support", "supported", "note", "only", "rev", "use", "linux"
    ])
    
    chunks_inventory = []
    global_word_counter = Counter()
    
    # Read text streams and calculate baseline metrics
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            data = json.loads(line)
            # Combine instruction text and raw manual responses
            text_pool = f"{data['instruction']} {data['response']}".lower()
            
            # Extract clean words (letters, numbers, and underscores)
            words = re.findall(r'\b[a-z0-9_]{3,15}\b', text_pool)
            filtered_words = [w for w in words if w not in stop_words and not w.isdigit()]
            
            # Save chunk data as a set for quick mathematical lookup
            chunks_inventory.append(set(filtered_words))
            global_word_counter.update(filtered_words)
            
    # Isolate the highest scoring technical keywords across the entire manual
    top_candidates = [word for word, count in global_word_counter.most_common(num_categories * words_per_category * 2)]
    if len(top_candidates) < num_categories:
        print("Error: Dataset lacks sufficient variance to extract clusters.")
        return
        
    # Step 1: Assign the absolute top frequent words as Category Anchor Seeds
    anchors = top_candidates[:num_categories]
    
    # Step 2: Set aside the next batch of top technical words to distribute into groups
    peripheral_keywords = top_candidates[num_categories : num_categories + (num_categories * words_per_category)]
    
    print(f"Automated Anchor Seeds Selected: {anchors}")
    print("Evaluating Co-occurrence math parameters across segments...")
    
    # Step 3: Run the co-occurrence matrix tracker
    co_occurrence_matrix = defaultdict(lambda: Counter())
    
    for chunk in chunks_inventory:
        # Check which anchor seeds reside in the current text slice
        active_anchors = [anchor for anchor in anchors if anchor in chunk]
        
        for word in chunk:
            if word in peripheral_keywords:
                for anchor in active_anchors:
                    # Increment the relationship weight between the word and the category anchor
                    co_occurrence_matrix[word][anchor] += 1
                    
    # Step 4: Group the peripheral words under their mathematically closest anchor link
    automated_module_map = {anchor.upper(): [anchor] for anchor in anchors}
    
    for word in peripheral_keywords:
        scores = co_occurrence_matrix[word]
        if scores:
            # Locate the specific anchor key holding the highest co-occurrence value
            closest_anchor = max(scores, key=scores.get)
            automated_module_map[closest_anchor.upper()].append(word)
        else:
            # Fallback tie-breaker to prevent structural omissions
            automated_module_map[anchors[0].upper()].append(word)
            
    # Step 5: Output clean, pasteable script syntax
    print("\nAUTOMATED MODULE MAP DISCOVERED!")
    print("=" * 65)
    print("Copy and paste the dictionary below directly into your training script:\n")
    
    print("module_map = {")
    for category_name, words_list in automated_module_map.items():
        # Ensure array output formats perfectly into your target file
        print(f'    "{category_name}": {words_list},')
    print("}")
    print("=" * 65)  
        
    # Ensure the local output directory exists on your storage path
    os.makedirs(os.path.dirname(MODULE_MAP_PATH), exist_ok=True)
    
    # Write the calculated dictionary natively to disk as valid JSON
    with open(MODULE_MAP_PATH, "w", encoding="utf-8") as f:
        # indent=4 creates clean, readable spacing inside your editor
        json.dump(automated_module_map, f, indent=4)
        
    print(f"Configuration Locked! Successfully saved module_map to:\n{MODULE_MAP_PATH}")
    print("=" * 65)
    
             
            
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
    if not os.path.exists(MODULE_MAP_PATH):
        print(f"Error: Could not find category configurations at {MODULE_MAP_PATH}. Please run Mode 1 first!")
        return
        
    with open(MODULE_MAP_PATH, "r", encoding="utf-8") as f:
        module_map = json.load(f)
             
    module_labels = []
    for i in range(len(X_raw)):        
        search_text = (X_raw[i] + " " + Y_raw[i]).lower()
        
        found_module = "GENERAL"
        max_matches = 0
        
        for module_id, keywords in module_map.items():
            match_count = 0
            for k in keywords:
                pattern = r'\b' + re.escape(k.lower()) + r'\b'
                if re.search(pattern, search_text):
                    match_count += 1
                
            if match_count > max_matches:
                max_matches = match_count
                found_module = module_id
            
        module_labels.append(found_module)
        
    encoder = LabelEncoder()
    Y_train_encoded = encoder.fit_transform(module_labels)
    num_classes = len(encoder.classes_)
    print(f"Target categories reduced to {num_classes} Modules: {encoder.classes_}")
    print(f"Class Distribution: {dict(zip(encoder.classes_, np.bincount(Y_train_encoded)))}")
    if num_classes <= 1:
        print("Error: Only one class found! The AI can not learn without variety")
        return
    
    print("Balancing Dataset (Oversampling minority classes without discarding majority data)...")
    max_samples = np.max(np.bincount(Y_train_encoded))
    
    X_balanced, Y_balanced = [], []
    
    for i in range(num_classes):
        indices = np.where(Y_train_encoded == i)[0]
        class_samples_count = len(indices)
        
        class_x, class_y = [], []  
        
        multiplier = int(np.ceil(max_samples / class_samples_count))        
              
        for idx in indices:
            original_text = X_train_list[idx]
            augmented_text = f"User query about {encoder.classes_[i]}: {original_text}" 
            
            class_x.extend([original_text, augmented_text] * (multiplier // 2 + 1))
            class_y.extend([i, i] * (multiplier // 2 + 1))
                   
        X_balanced.extend(class_x[:max_samples])
        Y_balanced.extend(class_y[:max_samples])
        
    X_final = np.array(X_balanced)
    Y_final = np.array(Y_balanced)
    
    print(f"New Balanced Training Size: {len(X_final)} samples total ({max_samples} per class)")
    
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
    
    os.makedirs(os.path.dirname(MODEL_SAVE_PATH), exist_ok=True)
    
    print(f"\n Saving Expert Model to: {MODEL_SAVE_PATH}")
    model.save(MODEL_SAVE_PATH)
    
    np.save(CLASSES_SAVE_PATH, encoder.classes_)
    print(f" Saving Class Labels to: {CLASSES_SAVE_PATH}")
    
    print("Training Complete! AI is born now")
    
# --- TEST IT OUT ---
if __name__ == "__main__":
    mode = input("Select Mode: [1] Create Training Data Set, [2] Discover Goup Categories, [3] Create AI:")
    if mode == "1":
        create_ai_dataset("./dataset/my_manuals", "./dataset/training_dataset/pro_expert_trainDataSet.jsonl")
    elif mode == "2":
        discover_and_group_categories(DATASET_PATH)
    elif mode == "3":
        build_and_train()
        