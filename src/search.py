import os
from pydoc import text
from sys import meta_path
from dotenv import load_dotenv
import faiss
from langchain.chat_models import init_chat_model
from opentelemetry import context
from src.vectorstore import FaissVectorStore
from langchain_groq import ChatGroq

load_dotenv()

class RAGSearch:
    def __init__(self,persist_dir:str = "faiss_store",embedding_model: str = "all-MiniLM-L6-v2",chunk_size: int = 1000,chunk_overlap: int=200) -> None:
        self.vectorstore = FaissVectorStore(persist_dir,embedding_model)
        # Load or build vectorstore
        faiss_path = os.path.join(persist_dir,"faiss.index")
        meta_path = os.path.join(persist_dir,"metadata.pkl")
        if not (os.path.exists(faiss_path) and os.path.exists(meta_path)):
           from data_loader import load_all_documents
           docs = load_all_documents("data")
           self.vectorstore.build_and_save_vectorstore(docs)
        else:
            self.vectorstore.load()
            self.llm = init_chat_model("groq:llama-3.3-70b-versatile")
            # print(f"[INFO] Loaded LLM: groq:llama-3.3-70b-versatile")

    def search_and_summarize(self,query:str,top_k:int = 3)-> str:
        results = self.vectorstore.query(query,top_k)
        texts = [r["metadata"].get("text","") for r in results if r["metadata"]]
        context = "\n\n".join(texts)
        if not context:
            return "No relevant information found."
        prompt = f"""Summarize the following context for the query :'{query}'\n\nContext:\n{context}"""
        response = self.llm.invoke([prompt])
        return response.content

        