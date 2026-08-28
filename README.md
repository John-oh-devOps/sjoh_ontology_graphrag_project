# GraphRAG & Ontology Knowledge Engine | Hybrid Router (Portfolio Version)

A decoupled, multi-environment AI Q&A agent utilizing **GraphRAG local indexing**, **Docling parsing**, and a **TensorFlow/Keras fallback router**.

---

## Architecture Overview

The system operates across three decoupled virtual environments to isolate dependencies:
* **Fast Router (`module_map.json`)**: Intercepts exact keyword queries for instant execution.
* **Neural Fallback (TensorFlow)**: Routes abstract/complex queries using an intent classification network.
* **GraphRAG Indexing**: Local graph-based semantic and object retrieval using Ollama.

---

## Architectural Rationale: Local Inference Stack

This project is explicitly designed to run on **Ollama** paired with lightweight local models (`qwen2.5:3b` + `nomic-embed-text`) rather than cloud APIs.

### Key Benefits:
* **Offline Operation:** Runs without an internet connection once models are pulled.
* **Low Hardware Footprint:** The `qwen2.5:3b` model is optimized for high accuracy on low resource usage(even CPU-only).
* **No Cloud Costs:** No document data or queries leave your machine, eliminating third-party data risks and token billing.


## Prerequisites

Ensure your host machine meets the following requirements before setup:

1. **Python 3.10+** installed.
2. **Ollama** installed and running locally (`http://localhost:11434`).
3. **Local Models Pulled**:
   ```bash
   ollama pull qwen2.5:3b
   ollama pull nomic-embed-text


## Setup Instructions
### 1. Clone the Repository
```bash
git clone <YOUR-GITHUB-REPO-URL>
cd sjoh_test_project
```
### 2. Set Up Decoupled Virtual Environments. Docling Environment (PDF Parsing)
```bash
# Create and activate virtual environment
python3 -m venv .docling_venv
source .docling_venv/bin/activate

# Install requirements
pip install -r requirements_docling.txt

# Deactivate when finished
deactivate
```

### 3. TrainAI Environment (TensorFlow)
```bash
# Create and activate virtual environment
python3 -m venv .trainai_venv
source .trainai_venv/bin/activate

# Install requirements
pip install -r requirements_trainai.txt

# Deactivate when finished
deactivate
```


### 4. GraphRAG Environment (Indexing & Agent)
```bash
# Create and activate virtual environment
python3 -m venv .graphrag_venv
source .graphrag_venv/bin/activate

# Install requirements
pip install -r requirements_graphrag.txt

# Deactivate when finished
deactivate
```


## How to Run the End-to-End Pipeline  

Run these steps in order on a fresh setup.  

Note: If pre-built models (.keras) and index outputs are already present in the repository, you can skip directly to Step 6.  

### Step 1: Convert Raw PDFs to Markdown (Docling). Place your raw .pdf input documents in the designated project input folders before running.  
```bash
# Activate virtual environment
source .docling_venv/bin/activate

# Run the PDF to Markdown converter
python sjoh_docling_converter_pdf_markdown.py

# Deactivate when finished
deactivate
```


### Step 2: Generate Training Dataset & Train Neural Router (TensorFlow/Keras). Generates the balanced dataset and trains the Keras intent classification fallback model.  
```bash
# Activate virtual environment
source .trainai_venv/bin/activate

# Run the dataset and Training for AI Model
python sjoh_dataset_training_ai.py

# Deactivate when finished
deactivate
```

### Step 3: Build Semantic Graph & Ontology (GraphRAG). Processes semantic relationships and indexes graph nodes across project domains.  
```bash
# Activate virtual environment
source .graphrag_venv/bin/activate

# Run the Manual markdown to GraphRAG with Ontoloty
python sjoh_ontology_semantic_graphrag.py

# Deactivate when finished
deactivate
```

### Step 4: Build Object Graph & Structured Entities (GraphRAG). Generates domain-specific object graphs and structural entity mappings.  
```bash
# Activate virtual environment
source .graphrag_venv/bin/activate

# Run the Sales data to GraphRAG with Terse RDF Triple Language-Turtle(nvidia_preorder.ttl)
python sjoh_ontology_object_graphrag.py

# Deactivate when finished
deactivate
```

### Step 5: Run GraphRAG Indexer for your project  
```bash
# Activate virtual environment
source .graphrag_venv/bin/activate

# Run Create GraphRAG Databases
python -m graphrag index --root ./projects/gpu_orders
python -m graphrag index --root ./projects/mft_manual
```

### Step 6: Launch the Interactive Hybrid Q&A Agent. Starts the CLI assistant powered by Fast Router + Keras Fallback + GraphRAG search.  
```bash
# Activate virtual environment
source .graphrag_venv/bin/activate

# Run the QnA Service for your Sampled AI and GraphRAG with Ontology
python sjoh_qna_graphrag_agent.py
```

### Quick Pipeline Summary 5 Steps  

| Pipeline Step | Script Name | Virtual Environment | Primary Function |
| :--- | :--- | :--- | :--- |
| **1. PDF Parsing** | `sjoh_docling_converter_pdf_markdown.py` | `.docling_venv` | `Document parsing & layout preservation` |
| **2. AI Model Training** | `sjoh_dataset_training_ai.py` | `.trainai_venv` | `Intent dataset build & Keras model training` |
| **3. Semantic Graph** | `sjoh_ontology_semantic_graphrag.py` | `.graphrag_venv` | `High-level semantic graph indexing` |
| **4. Object Graph** | `sjoh_ontology_object_graphrag.py` | `.graphrag_venv` | `Object entity & structure indexing` |
| **5. Assistant Agent** | `sjoh_qna_graphrag_agent.py` | `.graphrag_venv` | `Interactive agent CLI execution` |

### Troubleshooting & Notes  
Ollama Connection Error: Ensure the Ollama service is active (ollama serve) before running Steps 3, 4, or 5.  

Environment Isolation: Always verify you are running scripts in their designated virtual environments.  

Custom Prompts: Custom prompt templates (mft_manual and gpu_orders) are tracked by Git and located under projects/<project_name>/prompts/.  

module_map.json : The repository includes a hand-curated and verified `module_map.json` used by the Fast Router for high-speed keyword interception.  
Make sure to back up your custom keyword mappings before running since `sjoh_dataset_training_ai.py` overwrites this file during training.


### Live Demonstration  
---

## 📸 Live Demonstration & Multi-Project Execution Logs

The agent handles diverse queries across isolated project domains using a hybrid routing pipeline:

### Demo 1: Technical Manual & Command Definition (`mft_manual`)
*Showcases Keras Neural Intent Classification + GraphRAG Deep Entity Retrieval for hardware configuration tools.*

### Demo 2: Structured Entity & Order Tracking (`gpu_orders`)
*Showcases Sub-Millisecond Fast Keyword Intercept + Cross-Entity Order Aggregation.*

```text
=== GraphRAG Multi-Project Assistant ===
Select Project Directory:
[1] MFT Manual   (./projects/mft_manual)
[2] GPU Orders   (./projects/gpu_orders)
Enter choice [1 or 2]: 1

Active Project set to: ./projects/mft_manual
What can I help you with? [1]KOR [2]JPN [3]CHN, Default ENG tell me what MLXCONFIG is.
English Query: tell me what MLXCONFIG is.
Consulting the Local Expert Brain...
--- Predict Intent Debug Logs ---
Predicting the Local Expert Brain...
Expert Categories : ['FIRMWARE_IMAGE' 'FIRMWARE_UPDATE' 'GENERAL' 'MST_SERVICE' 'ORDER' 'PRODUCT']
len(expert_categories) : 6
class_idx: 3
---------------------------------
Return Value from get_ai_expertise: This is a 'MST_SERVICE' query (55.9% confidence)
Expert Opinion: General or low confidence (55.9% confidence)
Router Decision: Using LOCAL search for this query...

 Assistant Response from GraphRAG:

MLXCONFIG is a tool provided by NVIDIA for configuring and managing their networking devices, particularly those based on Mellanox ConnectX or similar technologies. It allows users to interact with various aspects of these network cards through command-line interfaces.

Here are some key points about MLXCONFIG:

1. **Device Configuration**: Users can configure settings such as MAC addresses, VLANs, and other parameters directly from the command line without needing to access the device's BIOS or firmware manually.
2. **XML-Based Configuration**: MLXCONFIG uses XML files to define configuration data. These XML files specify various TLV (Type-Length-Value) entries that represent different types of configurations for the network devices.
3. **TLV Entries**: The XML files contain TLV entries, which are structured data used by the device's firmware and drivers. Users can add or modify these TLV entries to customize their network devices according to specific requirements.
4. **XML2BIN Command**: MLXCONFIG includes a command called `xml2bin`, which converts an XML configuration file into a binary format that can be written directly to the device’s flash memory, effectively applying the configuration changes.
5. **NV Configuration**: Users can also create NV (Non-Volatile) configuration files using MLXCONFIG. These files are used for persistent storage of configurations and can be applied during boot-up or other initialization processes.
6. **XML2RAW Command**: Another useful command in MLXCONFIG is `xml2raw`, which converts XML TLV entries into a raw binary format that can be written to the device’s flash memory, similar to how `xml2bin` works but with different output formats.
7. **LifeCycle and Secure Firmware Updates**: MLXCONFIG supports creating configuration files for both Lifecycle (non-secure) and Secure Firmware Update (SFWU) purposes, allowing users to manage these updates efficiently.
8. **Support Platforms**: While primarily designed for Linux environments, MLXCONFIG can also be used in

Enter choice [1 or 2]: 2

Active Project set to: ./projects/gpu_orders
What can I help you with? [1]KOR [2]JPN [3]CHN, Default ENG how much were the GPU model sold?
English Query: how much were the GPU model sold?
Consulting the Local Expert Brain...
[Fast Router] Keyword match 'sold' -> Mode: 'ORDER'
Return Value from get_ai_expertise: This is a 'ORDER' query (95.0% confidence)
Expert Opinion: This is a ORDER issue (95.0% confidence)
Router Decision: Using LOCAL search for this query...

 Assistant Response from GraphRAG:

Based on the provided context data, there is no specific information about the quantity or price at which the GPUs were sold. The reports and orders only mention that reservations have been made for certain quantities of RTX 4080 SUPER and RTX 5090 models, but do not provide details on how many units were actually sold.

The relevant data points are:

- ORDER_0352B6E0 reserved 250 units of RTX 4080 SUPER.
- ORDER_14389445 reserved 1000 units of RTX 4080 SUPER.
- ORDER_C8314B50 reserved 101 units of RTX 4090.
- ORDER_9EA3EF85 reserved 10 units of RTX 5090.
- ORDER_DB536A94 reserved 50 units of RTX 4080 SUPER.
- ORDER_2F3813BD reserved 150 units of RTX 4090.
- ORDER_E1E96F3D reserved 500 units of RTX 5090.

Without additional financial or sales data, it is not possible to determine the quantity sold for these orders.