print("1. Testing basic imports...")
from crewai import Crew
from crewai.knowledge.source.crew_docling_source import CrewDoclingSource

print("2. Testing native docling-parse engine...")
import docling_parse

print("3. Testing underlying math engines...")
import torch
import onnxruntime as ort

print("4. Initializing the PDF Target...")
pdf_path = "../dataset/my_pdf/nvidia-firmware-tools-mft-documentation-v4-30-0.0.pdf"
source = CrewDoclingSource(file_paths=[pdf_path])

print("5. All checks passed without a Segfault!")