from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / 'data'
CHROMA_DIR = DATA_DIR / 'chroma_db'
PDF_DIR = DATA_DIR / 'pdfs'

# OpenRouter config
USER_AGENT = os.getenv("USER_AGENT", "ai-coding-agent/1.0")
OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY')
OPENROUTER_BASE_URL = os.getenv('OPENROUTER_BASE_URL', 'https://openrouter.ai/api')
MODEL_NAME = os.getenv('OPENROUTER_MODEL', 'openai/gpt-oss-20b:free')

# Embedding model (local sentence-transformers)
EMBEDDING_MODEL = os.getenv('EMBEDDING_MODEL', 'all-MiniLM-L6-v2')

# chunking
CHUNK_SIZE = int(os.getenv('CHUNK_SIZE', '1000'))
CHUNK_OVERLAP = int(os.getenv('CHUNK_OVERLAP', '200'))

# ensure directories exist
for d in [DATA_DIR, CHROMA_DIR, PDF_DIR]:
    d.mkdir(parents=True, exist_ok=True)
