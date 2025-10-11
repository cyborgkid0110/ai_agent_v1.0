"""Document ingestion: load PDFs and URLs, split into chunks, compute embeddings, store in Chroma.

This example uses sentence-transformers locally for embeddings and chromadb for vector storage.
"""
from pathlib import Path
from typing import List
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.utils import embedding_functions
from chromadb.config import Settings
from config import CHROMA_DIR, PDF_DIR, EMBEDDING_MODEL, CHUNK_SIZE, CHUNK_OVERLAP
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader, WebBaseLoader

client = chromadb.PersistentClient(path=str(CHROMA_DIR))
collection = client.get_or_create_collection(name='docs')

# local sentence-transformers model
_sbert = SentenceTransformer(EMBEDDING_MODEL)

def embed_texts(texts: List[str]):
    return _sbert.encode(texts, show_progress_bar=False, convert_to_numpy=True).tolist()


def ingest_pdf(path: str):
    loader = PyPDFLoader(path)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
    chunks = splitter.split_documents(docs)
    texts = [c.page_content for c in chunks]
    embeddings = embed_texts(texts)
    ids = [f"pdf-{Path(path).name}-{i}" for i in range(len(texts))]
    metadatas = [ { 'source': str(path) } for _ in texts ]
    collection.add(documents=texts, metadatas=metadatas, ids=ids, embeddings=embeddings)
    return len(texts)


def ingest_url(url: str):
    loader = WebBaseLoader(url)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
    chunks = splitter.split_documents(docs)
    texts = [c.page_content for c in chunks]
    embeddings = embed_texts(texts)
    ids = [f"url-{url}-{i}" for i in range(len(texts))]
    metadatas = [ { 'source': url } for _ in texts ]
    collection.add(documents=texts, metadatas=metadatas, ids=ids, embeddings=embeddings)
    return len(texts)


def list_collected():
    # return a simple inventory
    return collection.count()
