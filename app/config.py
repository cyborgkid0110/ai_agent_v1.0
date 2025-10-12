from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / 'data'
CHROMA_DIR = DATA_DIR / 'chroma_db'
PDF_DIR = DATA_DIR / 'pdfs'

# System prompt
prompt_file = os.getenv("SYSTEM_PROMPT_FILE")
if prompt_file and os.path.exists(prompt_file):
    with open(prompt_file, "r", encoding="utf-8") as f:
        SYSTEM_PROMPT = f.read().strip()
else:
    SYSTEM_PROMPT = "You are an assistant specialized in Python coding. Use retrieved documents as primary source."

# Cerebras config
CEREBRAS_API_KEY = os.getenv("CEREBRAS_API_KEY")
assert CEREBRAS_API_KEY is not None, "CEREBRAS_API_KEY must be set in environment variables or .env file."
CEREBRAS_MODEL = os.getenv("CEREBRAS_MODEL", "gpt-oss-120b")
CEREBRAS_MAX_TOKENS = int(os.getenv("CEREBRAS_MAX_TOKENS", "8192"))
CEREBRAS_TEMPERATURE = float(os.getenv("CEREBRAS_TEMPERATURE", "0.7"))
CEREBRAS_TOP_P = float(os.getenv("CEREBRAS_TOP_P", "0.9"))
CEREBRAS_REASONING_EFFORT = os.getenv("CEREBRAS_REASONING_EFFORT", "medium")

# Embedding model (local sentence-transformers)
EMBEDDING_MODEL = os.getenv('EMBEDDING_MODEL', 'all-MiniLM-L6-v2')

# chunking
CHUNK_SIZE = int(os.getenv('CHUNK_SIZE', '1000'))
CHUNK_OVERLAP = int(os.getenv('CHUNK_OVERLAP', '200'))

# ensure directories exist
for d in [DATA_DIR, CHROMA_DIR, PDF_DIR]:
    d.mkdir(parents=True, exist_ok=True)
