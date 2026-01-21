from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
import os

# ---- Configuration ----
DATA_DIR = "data"
PERSIST_DIR = "embeddings"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# ---- Step 1: Load documents ----
documents = []

for file_name in os.listdir(DATA_DIR):
    if file_name.endswith(".txt"):
        loader = TextLoader(os.path.join(DATA_DIR, file_name), encoding="utf-8")
        documents.extend(loader.load())

print(f"Loaded {len(documents)} documents")

# ---- Step 2: Split into chunks ----
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150
)

chunks = text_splitter.split_documents(documents)
print(f"Split into {len(chunks)} chunks")

# ---- Step 3: Create embeddings ----
embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL
)

# ---- Step 4: Store in ChromaDB ----
vector_store = Chroma.from_documents(
    documents=chunks,
    # collection_name=chunks,
    embedding=embeddings,
    persist_directory=PERSIST_DIR
)

print("Ingestion complete and Embeddings stored in ChromaDB")