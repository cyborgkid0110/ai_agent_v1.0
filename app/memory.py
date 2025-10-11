"""Memory management: session buffer + persistent vector memory using chroma collection 'memory'.

We store short human-readable summaries to the vector store so we can retrieve relevant past interactions.
"""
from typing import List
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings
from config import CHROMA_DIR, EMBEDDING_MODEL

client = chromadb.PersistentClient(path=str(CHROMA_DIR))
mem_col = client.get_or_create_collection(name='memory')
_model = SentenceTransformer(EMBEDDING_MODEL)


def save_memory(key: str, text: str):
    emb = _model.encode([text], convert_to_numpy=True).tolist()
    mem_col.add(documents=[text], metadatas=[{'key': key}], ids=[f"mem-{key}"], embeddings=emb)

def recall_similar(query: str, k: int = 3) -> List[dict]:
    emb = _model.encode([query], convert_to_numpy=True).tolist()[0]
    res = mem_col.query(query_embeddings=[emb], n_results=k, include=['documents','metadatas','distances'])
    out = []
    for docs, mets, dists in zip(res['documents'], res['metadatas'], res['distances']):
        for doc, meta, dist in zip(docs, mets, dists):
            out.append({'doc': doc, 'meta': meta, 'distance': dist})
    return out

