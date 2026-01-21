from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from prompts import build_prompt
from llm_client import HostedLLMClient

# -------------------- CONFIG --------------------

PERSIST_DIR = "embeddings"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
TOP_K = 3

LLM_MODEL_NAME = "mistralai/Mistral-7B-Instruct-v0.2:featherless-ai"

# -------------------- SETUP --------------------

# Embedding function (MUST match ingestion)
embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL
)

# Load existing ChromaDB from disk
vector_store = Chroma(
    persist_directory=PERSIST_DIR,
    embedding_function=embeddings
)

# Hosted LLM client (Hugging Face)
llm = HostedLLMClient(
    model_name=LLM_MODEL_NAME
)


# -------------------- CORE PIPELINE --------------------

def answer_question(question: str) -> str:
    """
    Answers a user question using Retrieval-Augmented Generation (RAG).

    Steps:
    1. Retrieve top-k relevant chunks from ChromaDB
    2. Build a strict prompt using retrieved context
    3. Generate answer using hosted LLM
    4. Enforce fallback if context is missing
    """

    # ---- Step 1: Retrieve relevant documents ----
    results = vector_store.similarity_search(question, k=TOP_K)

    if not results:
        return "I don't have information about that in the provided documents."

    # ---- Step 2: Build context from retrieved chunks ----
    context = "\n\n".join(doc.page_content for doc in results)

    # ---- Step 3: Build strict prompt ----
    prompt = build_prompt(
        context=context,
        question=question
    )

    # ---- Step 4: Generate answer ----
    response = llm.generate(prompt)

    return response.strip()