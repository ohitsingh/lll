

from pickle import TRUE
from typing import Any,List

from langchain_text_splitters import RecursiveCharacterTextSplitter
import numpy as np
from sentence_transformers import SentenceTransformer
from torch import chunk


class EmbeddingPipeline:
    def __init__(self,model_name:str="all-MiniLM-L6-v2",chunk_size: int =1000, chunk_overlap:int = 200) -> None:

        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.model = SentenceTransformer(model_name)
        print(f"[INFO] Loaded embedding model: {model_name}")
    
    def chunk_documents(self,documents:List[Any])-> List[Any]:
        splitter = RecursiveCharacterTextSplitter(
            chunk_size = self.chunk_size,
            chunk_overlap = self.chunk_overlap,
            length_function = len,
            separators= ["\n\n", "\n", " ", ""]
        )

        chunks = splitter.split_documents(documents)
        print(f"[INFO] Split {len(documents)} into {len(chunks)} chunks")
        return chunks
    
    def embed_documents(self,chunks: List[Any])-> np.ndarray:
        texts = [doc.page_content for doc in chunks]
        print(f"[INFO] generating embedding for {len(texts)} chunks...")
        embeddings = self.model.encode(texts,show_progress_bar=True,convert_to_numpy=True)
        print(f"[INFO] Embedding Shape: {embeddings.shape}")
        return embeddings
        