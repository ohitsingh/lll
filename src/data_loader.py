from pathlib import Path
from typing import List,Any
from langchain_community.document_loaders import PyMuPDFLoader,PyPDFLoader,TextLoader,CSVLoader
from langchain_community.document_loaders import Docx2txtLoader
from langchain_community.document_loaders.excel import UnstructuredExcelLoader
from langchain_community.document_loaders import JSONLoader

# function to load all documents from data directory
def load_all_documents(data_dir: str) -> List[Any]:
    data_path = Path(data_dir).resolve()
    print(f"[DEBUG] Data Path :{data_path}")
    documents = []

    # PDF files
    pdf_files = list(data_path.glob("**/*.pdf"))
    print(f"[DEBUG] Found {len(pdf_files)} PDF files :{[str(f) for f in pdf_files]}")

    for pdf_file in pdf_files:
        print(f"[DEBUG] Loading PDF {pdf_file}")

        try:
            loader = PyPDFLoader(str(pdf_file)).load()
            documents.extend(loader)
        except Exception as e:
            print(f"[ERROR] Failed to load pdf {pdf_file} :{e}")
    return documents


