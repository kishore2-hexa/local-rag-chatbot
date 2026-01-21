# local-rag-chatbot
This project is a Retrieval-Augmented Generation (RAG) chatbot that answers questions strictly based on local documents.
Documents are embedded and stored locally
Queries retrieve relevant chunks using vector search
Answers are generated using a hosted LLM
If information is not present in documents, the system refuses to answer

🗂 Project Structure
rag-chatbot/
├── data/               # Input documents (.txt files)
├── ingest.py           # Document ingestion script
├── rag_pipeline.py     # Core RAG logic
├── llm_client.py       # Hosted LLM integration
├── prompts.py          # Strict grounding prompt
├── api.py              # FastAPI backend
├── app.py              # Streamlit UI
├── requirements.txt    # Python dependencies

⚙️ Prerequisites
Python 3.10 or higher
Internet connection (for hosted LLM)
Hugging Face account (free)


🚀 Step-by-Step Setup (First-Time Run)

1) Clone the repository
git clone <github-repo-url>
cd local-rag-chatbot

2️) Create and activate virtual environment
If prompted by the IDE that “File requirements.txt contains project dependencies. Would you like to create a virtual environment using it?”, click “No”.
Windows
	To create: python -m venv venv
	To activate: venv\Scripts\activate
Mac / Linux
	To create: python3 -m venv venv
	To activate: source venv/bin/activate
  
3️) Install dependencies

Upgrading the pip and base tooling will help in resolving the dependencies faster.
Upgrade pip:
python -m pip install --upgrade pip setuptools wheel

Install Torch CPU Wheel to avoid the slowest part later:
pip install torch --index-url https://download.pytorch.org/whl/cpu

pip install -r requirements.txt --verbose
Note: This will take too long

4️) Add Hugging Face API token
Create a file named .env in the project root:

HF_API_TOKEN=hf_your_token_here

📌 How to get token:
Go to https://huggingface.co/settings/tokens
Create an access token of type “Read”
Copy and paste it above
❗ Do NOT commit .env to GitHub.

5️) Add documents to ingest
Put your documents inside the data/ folder.

Example:
data/
└── Learning_Policy.txt
Note: There is already a sample file called documents inside the data folder.

6️) Ingest documents (IMPORTANT)

Ensure that python interpreter is set properly.

Run this once whenever documents change:
python ingest.py
Note: Use the above command, don’t run thorugh ‘run’ icon because sometimes interpreter mismatch may happen.

This will:
Split documents into chunks
Create embeddings
Store them locally in a vector database

7️) Start the backend API
uvicorn api:app --reload

Verify backend is running:
Open browser → http://127.0.0.1:8000/docs

8️) Start the UI (in a new terminal)
Don’t forget to activate venv in the new terminal.
streamlit run app.py

The UI will open automatically in your browser.

🧪 How to Use
Type a question related to your documents and then enter
Get an answer grounded strictly in document content

If information is not present, the chatbot will respond:
I don't have information about that in the provided documents.
