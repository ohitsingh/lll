from src.data_loader import load_all_documents
from src.embedding import EmbeddingPipeline
from src.vectorstore import FaissVectorStore
from src.search import RAGSearch

if __name__ == "__main__":
    # docs = load_all_documents("data")
    store = FaissVectorStore("faiss_store")
    # store.build_and_save_vectorstore(docs)
    # print(f"Documents Loaded: {len(docs)}")
    # chunks = EmbeddingPipeline().chunk_documents(docs)
    # vectors = EmbeddingPipeline().embade_documents(chunks)
    # print(vectors)
    store.load()
    # print(store.query("What is ETF?", top_k=3))

    rag_search = RAGSearch()
    query = "What is ETF?"
    summary = rag_search.search_and_summarize(query)
    print(f"Query: {query}\nSummary: {summary}")