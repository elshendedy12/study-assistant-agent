from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

class SimpleRAG:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        self.db = Chroma(
            persist_directory="rag_store",
            embedding_function=self.embeddings
        )

    # ---------------- ADD FILE ----------------
    def add_pdf(self, path):
        loader = PyPDFLoader(path)
        docs = loader.load()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

        chunks = splitter.split_documents(docs)
        self.db.add_documents(chunks)

        return f"Added {len(chunks)} chunks"

    # ---------------- ASK ----------------
    def ask(self, question):
        results = self.db.similarity_search(question, k=3)

        context = "\n".join([r.page_content for r in results])

        return f"""
Answer based on document:

Context:
{context}

Question:
{question}
"""