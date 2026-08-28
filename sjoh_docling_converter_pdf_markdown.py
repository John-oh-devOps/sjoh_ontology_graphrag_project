import json
import os
from pathlib import Path

from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, XBRLFormatOption, PdfFormatOption
# from docling.models.granite_docling_model import GraniteDoclingModel

# Ensure target directories exist on disk
source_file_path = "./dataset/my_pdf/nvidia-firmware-tools-mft-documentation-v4-30-0.0.pdf"
target_md_output_path = "./projects/mft_manual/txt_desc/nvidia_mft_parsed_manual.md"
target_json_output_path = "./projects/mft_manual/txt_desc/nvidia_mft_parsed_manual.json"

def get_converter(file_extension: str) -> DocumentConverter:
    ext = file_extension.lower()
    
    # XBRL format
    if ext in [".xbrl", ".xml"]:
        return DocumentConverter(
            format_options={
                InputFormat.XML_XBRL: XBRLFormatOption(
                    enable_remote_fetch=True,
                    taxonomy=Path("./taxonomy/") if os.path.exists("./taxonomy/") else None
                )
            }
        )    
    # PDF format
    elif ext == ".pdf":
        pipeline_options = PdfPipelineOptions()
        pipeline_options.do_table_structure = True
        pipeline_options.do_ocr = True
        
        return DocumentConverter(
            format_options={
                InputFormat.PDF: PdfFormatOption(
                    pipeline_options=pipeline_options                    
                )
            }
        )
    else:
        return DocumentConverter()

if __name__ == "__main__":
    mode = input("Select Mode: [1] Convert PDF to Markdown:")
    if mode == "1":
        print("Start Converting... Please wait.")
        
        # 1. Run the deterministic layout engine        
        file_path = Path(source_file_path)
        
        if not file_path.exists():
            print(f"File not found at {source_file_path}")
            exit(1)
            
        # 2. Export the entire text and table history
        converter_chosen = get_converter(file_path.suffix)
        conversion_result = converter_chosen.convert(file_path)                
        # full_document_markdown = conversion_result.document.export_to_markdown()
        # full_document_json = conversion_result.document.save_as_json()
        
        # 3. Write natively to disk
        os.makedirs(os.path.dirname(target_md_output_path), exist_ok=True)
        conversion_result.document.save_as_markdown(target_md_output_path)
        print(f"Success! Complete manual saved to: {target_md_output_path}")
        
        os.makedirs(os.path.dirname(target_json_output_path), exist_ok=True)
        conversion_result.document.save_as_json(target_json_output_path)
        print(f"Success! Complete manual saved to: {target_json_output_path}")