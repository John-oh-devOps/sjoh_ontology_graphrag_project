import os
import re
import shutil
import socket
from typing import List, Optional
# from google import genai
from dotenv import load_dotenv
from pydantic import BaseModel, Field

from crewai import Agent, Crew, Process, Task, LLM
from crewai.knowledge.source.crew_docling_source import CrewDoclingSource
#from crewai.utilities.paths import db_storage_path

# os.environ["CREWAI_STORAGE_DIR"] = "./.crewai_cache_ollama"
os.environ["CREWAI_STORAGE_DIR"] = "./.crewai_cache_gemini"
os.environ["PYTHONWARNINGS"] = "ignore"
os.environ["HTTPX_TIMEOUT"] = "1800.0"
os.environ["LITELLM_LOCAL_TIMEOUT"] = "1800.0"

_old_getaddrinfo = socket.getaddrinfo
def new_getaddrinfo(*args, **kwargs):
    responses = _old_getaddrinfo(*args, **kwargs)
    return [r for r in responses if r[0] == socket.AF_INET]
socket.getaddrinfo = new_getaddrinfo

# 1. Setup
load_dotenv()

# Gemini
api_key = os.getenv("GRAPHRAG_API_KEY")

# =====================================================================
# SWEEP AWAY OF PREVIOUS DATABASE
# =====================================================================
try:
    vector_store_path = os.path.expanduser("~/.local/share/sjoh_test_project/")
    print(f"Cleanup path: {vector_store_path}")
    
    if os.path.exists(vector_store_path):
        shutil.rmtree(vector_store_path)
        print(f"Successfully Done")
except Exception as e:
    print(f"Could not execute database reset: {e}")

# =====================================================================
# PHASE 1: RE-INTEGRATED PYDANTIC CONTRACT MATRICES
# =====================================================================
class ToolItem(BaseModel):
    tool_name: str = Field(description="The exact name of the executable tool binary inside the package (e.g., 'flint', 'mlxconfig').")
    category: str = Field(description="The operational domain group the tool belongs to, such as 'Firmware Update and Configuration' or 'Debug and Diagnostics'.")
    description: str = Field(description="A summary detailing the target utility function, parameters handled, and structural actions performed by the tool.")
    supported_operating_systems: List[str] = Field(description="A list of operating systems where this specific binary execution is supported (e.g., 'Linux', 'Windows', 'FreeBSD').")

class DependencyItem(BaseModel):
    package_name: str = Field(description="The identifying name of the prerequisite component or library package.")
    required_version: str = Field(description="Minimum or precise version constraint string required by the toolchain setup.")
    target_environment: str = Field(description="The specific context host system platform requiring this module context (e.g., 'Linux', 'Windows').")

class OSPlatformSupportItem(BaseModel):
    operating_system: str = Field(description="The explicit OS distribution brand and version reference string (e.g., 'RH/Centos 8.1', 'Ubuntu 24.04').")
    architecture: str = Field(description="The underlying hardware CPU instruction set platform profile (e.g., 'x86_64', 'ARM64', 'PPC64LE').")
    validation_status: str = Field(description="The testing and operational readiness state assigned to the framework build matrix entry.")

class FlashTypeItem(BaseModel):
    vendor: str = Field(description="The manufacturing brand entity of the storage component (e.g., 'Winbond', 'Macronix', 'Micron').")
    flash_family: str = Field(description="The product line macro category descriptor configuration group identifier.")
    tested_part_numbers: List[str] = Field(description="An explicit collection array containing specific hardware part numbers verified by quality assurance workflows.")

class NetworkDeviceSupportItem(BaseModel):
    hardware_generation: str = Field(description="The conceptual evolutionary family category or generation block grouping (e.g., 'Group II/5th Generation').")
    product_name: str = Field(description="The marketing or commercial technical model identification naming of the physical board network interface or switch silicon.")

class FirmwareVersionItem(BaseModel):
    device_name: str = Field(description="The core adapter card description reference or legacy Host Channel Adapter nomenclature descriptor.")
    bundled_firmware_version: str = Field(description="The exact engineering version index notation string of the shipping payload microcode block.")
    flexboot_version: Optional[str] = Field(default=None, description="The specialized pre-boot option ROM framework build iteration tag, if applicable.")
    uefi_version: Optional[str] = Field(default=None, description="The Unified Extensible Firmware Interface integration metadata tracking index code, if available.")

class KnownIssueItem(BaseModel):
    internal_reference_id: str = Field(description="The structural engineering problem ticket reference identifier index string used inside company tracker database platforms.")
    issue_summary: str = Field(description="A robust structural definition detailing the root error behavior symptoms, system crashes, or anomalous state profiles.")
    workaround: Optional[str] = Field(default=None, description="The temporary tactical sequence modification action or terminal cmd line fix required to avert runtime failure.")
    keywords: List[str] = Field(description="Tag markers extracted out of documentation text paths used for searching domain indexing catalogs.")
    discovered_in_version: Optional[str] = Field(default=None, description="The baseline build sequence code iteration identifier index where the regression anomaly first manifested.")
    fixed_in_release: Optional[str] = Field(default=None, description="The product software deployment revision version index milestone that permanently rectifies the bug state.")

class MasterDocumentSchema(BaseModel):
    document_title: str = Field(description="The complete, official corporate product catalog document designation title.")
    software_package_name: str = Field(description="The acronym or official designation of the enterprise application toolset suite package.")
    release_version: str = Field(description="The product package iteration milestone identifier sequence code metric indexing parameters.")
    release_date: Optional[str] = Field(default=None, description="The official legal validation publishing timeline date stamp vector configuration sequence parameter data.")
    intended_audience: Optional[str] = Field(default=None, description="A definition mapping target technical personas tasked with implementing configuration procedures.")
    
    # Nested Repeating Tabular Block Elements
    package_tools: List[ToolItem] = Field(default=[], description="Comprehensive collection listing of executable helper command applications packed natively within this bundle artifact matrix framework.")
    software_dependencies: List[DependencyItem] = Field(default=[], description="Array structure map definitions capturing external third-party software environment configuration baseline requirements parameters.")
    supported_operating_systems: List[OSPlatformSupportItem] = Field(default=[], description="Multi-platform compilation execution eligibility operational compatibility catalog mappings vectors matrix list definitions tracking profiles.")
    supported_flash_types: List[FlashTypeItem] = Field(default=[], description="Qualified solid-state NVRAM peripheral target board components extraction table lists.")
    supported_hardware_devices: List[NetworkDeviceSupportItem] = Field(default=[], description="Physical enterprise networking controller adapter array nodes and framework routing structural elements compatibility index inventory.")
    firmware_baselines: List[FirmwareVersionItem] = Field(default=[], description="Detailed standard out baseline references configuration baseline software metadata index maps.")
    known_issues: List[KnownIssueItem] = Field(default=[], description="Categorized inventory mapping structural engine operational bugs regressions edge case traps lifecycle tracking charts data schemas.")

# =====================================================================
# PHASE 2: HARDWARE ENVIRONMENT CONNECTION
# =====================================================================
os.environ["EMBEDDINGS_OLLAMA_MODEL_NAME"] = "nomic-embed-text"

# local_used_llm = LLM(
#     model="ollama/gemma2:2b",
#     base_url="http://localhost:11434",
#     temperature=0.0
# )

local_used_llm = LLM(
    model="gemini/gemini-2.5-flash",    
    api_key=api_key
)

# local_embedder_setup = {
#     "provider": "ollama",
#     "config": {
#         "model": "nomic-embed-text",
#         "base_url": "http://localhost:11434"
#     }
# }

local_embedder_setup = {
    "provider": "google-generativeai",
    "config": {
        "model": "models/text-embedding-004",
        "api_key": api_key
    }
}


# =====================================================================
# PHASE 3: SEMANTIC DOCUMENT CONTEXT PROCESSING
# =====================================================================
current_pdf_path = "./dataset/my_pdf/nvidia-firmware-tools-mft-documentation-v4-30-0.0.pdf"

#crewAI path
crewai_path = "./knowledge/dataset/my_pdf"
target_crewai_destination = os.path.join(crewai_path, "nvidia-firmware-tools-mft-documentation-v4-30-0.0.pdf")
os.makedirs(crewai_path, exist_ok=True)

if os.path.exists(current_pdf_path) and not os.path.exists(target_crewai_destination):
    shutil.copy(current_pdf_path, target_crewai_destination)
    print(f"Safely Mirrored: {target_crewai_destination}")
elif not os.path.exists(current_pdf_path) and os.path.exists(target_crewai_destination):
    print(f"Could not find {current_pdf_path}")


pdf_path = "./dataset/my_pdf/nvidia-firmware-tools-mft-documentation-v4-30-0.0.pdf"

# Initialize the Docling extraction core
docling_knowledge_base = CrewDoclingSource(
    file_paths=[pdf_path],
    chunk_size=1500, # Tailored context window boundaries
    chunk_overlap=150
)

# =====================================================================
# PHASE 4: SPECIALIZED MACHINE ROLES
# =====================================================================
extraction_worker = Agent(
    role="System Manual Extraction Specialist",
    goal="Scan documentation text targets line-by-line to extract specific firmware tools parameters.",
    backstory="You are an algorithmic reading parser optimized to pull names, versions, dependencies, support lists, and ticket lists from structured system texts.",
    verbose=True,
    llm=local_used_llm
)

schema_serializer = Agent(
    role="Advanced Firmware JSON Engineer",
    goal="Take structural data entries and consolidate them into perfect, clean validation models.",
    backstory="You are an expert compiler that maps messy parameters directly to strict Pydantic definitions without changing strings or data structures.",
    verbose=True,
    llm=local_used_llm
)

# =====================================================================
# PHASE 5: RE-ENGINEERED STEP-BY-STEP EXTRACTION TASKS
# =====================================================================
# Task 1 isolates text targets so the model isn't trying to generate JSON syntax yet
document_extraction_task = Task(
    description=(
        "Examine the document text. Identify and pull the following specific information:\n"
        "1. Document Title, Software Package Name, and Release Details.\n"
        "2. List of executable tools (like flint, mlxconfig) with categories, descriptions, and supported OS groups.\n"
        "3. Prerequisite dependencies (package name, version required, target environment).\n"
        "4. Operating System support rows, Flash memory type entries, and Network hardware nodes.\n"
        "5. Standard out firmware baseline versions and Known issue problem tickets (Reference ID, summary, workaround, keywords, version numbers)."
    ),
    expected_output="A detailed and structured raw text summary outlining all extracted sections and metadata parameters.",
    agent=extraction_worker
)

# Task 2 maps the extracted text block straight into your MasterDocumentSchema
pydantic_serialization_task = Task(
    description=(
        "Take the text summary provided by the extraction specialist and map the data points "
        "exactly into their matching schema boxes. Ensure numerical values match their data types "
        "and lists are separated cleanly into distinct data rows."
    ),
    expected_output="A strict JSON instance output structure matching the MasterDocumentSchema contract template configuration format.",
    agent=schema_serializer,
    output_json=MasterDocumentSchema # This line forces the final output to pass through your exact contract validation rules
)

# =====================================================================
# PHASE 6: PIPELINE EXECUTION
# =====================================================================
mft_doc_crew = Crew(
    agents=[extraction_worker, schema_serializer],
    tasks=[document_extraction_task, pydantic_serialization_task],
    knowledge_sources=[docling_knowledge_base],
    embedder=local_embedder_setup, # Forces vector math parameters to run locally
    process=Process.sequential,
    verbose=True
)    

# Save the pydantic to markdown
def save_markdown(input: MasterDocumentSchema, path: str):
    if not input:
        print("Error: No schema data provided")
        return
    
    print(f"Start save_markdown to {path}")
    md_blocks = []
    
    # Master Metadata Header
    md_blocks.append(f"# {input.document_title or 'MFT Technical Documentation'}")
    md_blocks.append(f"**Software Suite:** {input.software_package_name}")
    md_blocks.append(f"**Release Version Milestone:** {input.release_version}")
    if input.release_date:
        md_blocks.append(f"**Publishing Release Date:** {input.release_date}")
    if input.intended_audience:
        md_blocks.append(f"**Target Intended Audience Profile:** {input.intended_audience}")
    md_blocks.append(f"\n---\n")
    
    # Section 1: Package Executable Tools List
    if input.package_tools:
        md_blocks.append(f"## 1. Embedded Package Executable Application Tools")
        for tool in input.package_tools:
            md_blocks.append(f"### TOOL: {tool.tool_name}")
            md_blocks.append(f"- **Operational Category Group:** {tool.category}")
            md_blocks.append(f"- **Functional Technical Description:** {tool.description}")
            md_blocks.append(f"- **Cross-Platform Compilation Support:** {', '.join(tool.supported_operating_systems)}\n")
            
    # Section 2: External Dependencies
    if input.software_dependencies:
        md_blocks.append(f"## 2. Prerequisite Software environment Dependencies")
        for dep in input.software_dependencies:
            md_blocks.append(f"- **Target Module/Library:** `{dep.package_name}`")
            md_blocks.append(f"  - **Required Constraint Version:** {dep.required_version}")
            md_blocks.append(f"  - **Target Host Environment Profile:** {dep.target_environment}\n")
    
    # Section 3: Operating System Mappings
    if input.supported_operating_systems:
        md_blocks.append(f"## 3. Multi-Platform OS and CPU Architecture Support Matrix")
        for os_item in input.supported_operating_systems:
            md_blocks.append(f"- **Operating System Distribution:** Reference String: `{os_item.operating_system}`")
            md_blocks.append(f"  - **CPU Instruction Set Profile:** {os_item.architecture}")
            md_blocks.append(f"  - **Framework Operational Readiness Status:** {os_item.validation_status}\n")
            
    # Section 4: Flash Component Hardware Verification Tables
    if input.supported_flash_types:
        md_blocks.append(f"## 4. Validated Solid-State NVRAM Peripheral Flash Components")
        for flash in input.supported_flash_types:
            md_blocks.append(f"### Vendor Storage Brand Entity: {flash.vendor}")
            md_blocks.append(f"- **Product Line Macro Family Identifier:** {flash.family}")
            md_blocks.append(f"- **Verified Hardware Part Numbers:** {', '.join(flash.tested_part_numbers)}\n")
            
    # Section 5: Hardware Networking Interface Controllers
    if input.supported_hardware_devices:
        md_blocks.append(f"## 5. Physical Networking Controller Adapter Support Inventory")
        for hw in input.supported_hardware_devices:
            md_blocks.append(f"- **Hardware Family Generation Block:** {hw.hardware_generation}")
            md_blocks.append(f"  - **Commercial Switch/Adapter Product Model:** {hw.product_name}\n")
            
    # Section 6: Bundled Microcode Firmware Baselines
    if input.firmware_baselines:
        md_blocks.append(f"## 6. Engineering Standard Out Payload Firmware Baselines")
        for fw in input.firmware_baselines:
            md_blocks.append(f"### Adapter Device Nomenclature: {fw.device_name}")
            md_blocks.append(f"- **Bundled Microcode Core Version:** {fw.bundled_firmware_version}")
            if fw.flexboot_version:
                md_blocks.append(f"- **Pre-Boot Option ROM Flexboot Tag:** {fw.flexboot_version}")
            if fw.uefi_version:
                md_blocks.append(f"- **Integration Metadata UEFI Index Code:** {fw.uefi_version}")
    md_blocks.append("")
    
    # Section 7: Known Issues Ticket Logs
    if input.known_issues:
        md_blocks.append(f"## 7. Operational Regression Engine Bug and Lifecycle Tracking Logs")
        for issue in input.known_issues:
            md_blocks.append(f"### Ticket Reference ID Index: {issue.internal_reference_id}")
            md_blocks.append(f"- **Root Error Symptom Profile Summary:** {issue.issue_summary}")
            if issue.workaround:
                md_blocks.append(f"- **Tactical Sequence Modification Action:** {issue.workaround}")
            if issue.discovered_in_version:
                md_blocks.append(f"- **Manifested Initial Build sequence:** {issue.discovered_in_version}")
            if issue.fixed_in_release:
                md_blocks.append(f"- **Permanent Rectificaiton Deployment Milestone:** {issue.fixed_in_release}")
            md_blocks.append(f"- **Search Index Catalog Keywords:** {', '.join(issue.keywords)}\n")
    
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(md_blocks))
        
    print(f"Saved Markdown Successfully : {path}")
    
# --- TEST IT OUT ---
if __name__ == "__main__":
    print("::: Now Ready To Start :::")
    
    mode = input("Select Mode: [1] Extract Code:")
    if mode == "1":
        execution_result = mft_doc_crew.kickoff()
        pydantic_data = None
        
        print("Start Analyzing Output")
        
        # Fallback Layer
        if hasattr(execution_result, 'pydantic') and execution_result.pydantic:
            pydantic_data = execution_result.pydantic
            print("Successfully captured pydantic data")
        
        elif hasattr(execution_result, 'json_dict') and execution_result.json_dict:
            try:
                pydantic_data = MasterDocumentSchema.model_validate(execution_result.json_dict)
            except Exception as validation_err:
                print(f"Failed on JSON format: {validation_err}")
        
        elif hasattr(execution_result, 'raw') and execution_result.raw:
            raw_output_text = execution_result.raw
            json_match = re.search(r"```json\s*(.*?)\s*```", raw_output_text, re.DOTALL)
            json_string = json_match.group(1) if json_match else raw_output_text
            
            try:
                pydantic_data = MasterDocumentSchema.model_validate_json(json_string)
                print("Successfully extract JSON from the raw data")
            except Exception as parse_err:
                print(f"Failed Snapshot of raw data: {raw_output_text[:400]}")
            
        # Hand the validated data to make a markdown file
        if pydantic_data:
            target_md_file = "./projects/mft_manual/txt_desc/nvidia_mft_extracted_code.md"
            save_markdown(pydantic_data, target_md_file)
        else:
            print("Could not extract parameters")