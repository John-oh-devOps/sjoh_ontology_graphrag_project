import os
import uuid
import pandas as pd
from rdflib import Graph, Namespace, Literal, URIRef, RDF
from pyshacl import validate

# Define Corporate Namespace
NV = Namespace("http://schema.nvidia.com/sales#")
XSD = Namespace("http://www.w3.org/2001/XMLSchema#")

def process_chat_reservation(chat_input, ontology_file=None):
    """
    Receives chat data, builds semantic instance, validates against SHACL, 
    and outputs Microsoft GraphRAG structured tables.
    """
    if ontology_file is None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        ontology_file = os.path.join(base_dir, "nvidia_preorder.ttl")
        
    print(f"--- Processing Chat Input for User: {chat_input['user']} ---")
    print(f"--- Loading ontology safely from: {ontology_file}")
    
    
    # 1. Load the core Ontology and Rules
    g = Graph()
    g.parse(ontology_file, format="turtle")
    
    # 2. Translate Chat Input to RDF Triples
    order_id = f"ORDER_{uuid.uuid4().hex[:8].upper()}"
    order_uri = NV[order_id]
    
    # Determine the Product URI based on string matching (simulating NLP resolution)
    product_mapping = {
        "RTX 5090": NV.RTX_5090,
        "RTX 4090": NV.RTX_4090,
        "RTX 4080 SUPER": NV.RTX_4080_SUPER
    }
    target_product_uri = product_mapping.get(chat_input["gpu_name"])

    # Build the instance graph
    g.add((order_uri, RDF.type, NV.PreOrder))
    g.add((order_uri, NV.reservationDate, Literal(chat_input["reservation_date"], datatype=XSD.date)))
    g.add((order_uri, NV.orderQuantity, Literal(chat_input["quantity"], datatype=XSD.integer)))
    
    if target_product_uri:
        g.add((order_uri, NV.hasProduct, target_product_uri))
    
    if chat_input.get("shipping_date"):
        g.add((order_uri, NV.shippingDate, Literal(chat_input["shipping_date"], datatype=XSD.date)))

    # 3. Apply the SHACL Semantic Firewall
    print("Executing SHACL Strict Validation...")
    conforms, results_graph, results_text = validate(
        data_graph=g,
        shacl_graph=g, # Rules are in the same file
        data_graph_format="turtle",
        inference="rdfs",
        abort_on_first=False,
        meta_shacl=False,
        advanced=True
    )

    if not conforms:
        print("\n[!] VALIDATION FAILED. GraphRAG pipeline aborted.")
        print(results_text)
        return

    print("[V] Validation Passed. Generating Microsoft GraphRAG Payload...\n")
    
    # 4. Generate Microsoft GraphRAG Tabular Payloads
    # GraphRAG requires specific columns: Entities (title, type, description) and Relationships (source, target, description)
    
    input_folder = "./projects/gpu_orders/input"
    os.makedirs(input_folder, exist_ok=True)
    
    # Create a unique filename for this specific transaction run
    file_name = f"ontology_pre_order_{order_id}.txt"
    output_path = os.path.join(input_folder, file_name)
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"=== NVIDIA SEMANTIC TRANSACTION REPORT: {order_id} ===\n")
        f.write(f"TITLE: {chat_input['user']}\n")
        f.write(f"TYPE: CLIENT\n")
        f.write(f"DESCRIPTION: Enterprise customer placing GPU reservations.\n\n")

        f.write(f"SOURCE: {chat_input['user']}\n")
        f.write(f"TARGET: {order_id}\n")
        f.write(f"DESCRIPTION: {chat_input['user']} placed reservation {order_id}.\n")

        f.write(f"TITLE: {order_id}\n")
        f.write(f"TYPE: PreOrder\n")
        f.write(f"DESCRIPTION: A pre-order reservation placed on {chat_input['reservation_date']} for {chat_input['quantity']} units.\n")
        
        f.write(f"TITLE: {chat_input['gpu_name']}\n")
        f.write(f"TYPE: GraphicsCard\n")
        f.write(f"DESCRIPTION: An NVIDIA Master Data graphics card product.\n\n")
        
        f.write(f"SOURCE: {order_id}\n")
        f.write(f"TARGET: {chat_input['gpu_name']}\n")
        f.write(f"DESCRIPTION: This order formally reserves {chat_input['quantity']} units of {chat_input['gpu_name']} to be shipped on {chat_input['shipping_date']}.\n")

    print(f"[V] GraphRAG Input Manifest locked and saved to: {output_path}")
    

if __name__ == "__main__":
    chat_payload = {
        "user": "EnterpriseClient_03",
        "gpu_name": "RTX 4080 SUPER",
        "quantity": 1000,
        "reservation_date": "2026-07-03",
        "shipping_date": "2026-08-15" 
    }
    
    process_chat_reservation(chat_payload)