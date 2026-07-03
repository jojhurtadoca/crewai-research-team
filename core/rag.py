from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

class CrewResearchRAG:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-miniLM-L6-v2")
        self.vector_store = None

    def index_research(self, documents: list):
        splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=100)
        docs = splitter.create_documents(documents)
        self.vector_store = FAISS.from_documents(docs, self.embeddings)

    def search(self, query: str):
        if not self.vector_store: return ""
        return self.vector_store.similarity_search(query, k=3)

research_rag = CrewResearchRAG()
