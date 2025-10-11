"""High-level retriever that uses the docs collection and memory to build context for the LLM.

It gathers:
- top-k doc chunks from `docs` collection
- top-k memory entries from `memory` collection
and formats a prompt for the LLM.
"""
from config import CHUNK_SIZE
import chromadb
from chromadb.config import Settings
from config import CHROMA_DIR
from sentence_transformers import SentenceTransformer

client = chromadb.PersistentClient(path=str(CHROMA_DIR))
col_docs = client.get_or_create_collection(name='docs')
col_mem = client.get_or_create_collection(name='memory')
_model = SentenceTransformer('all-MiniLM-L6-v2')


def _embed(text):
    return _model.encode([text], convert_to_numpy=True).tolist()[0]


def retrieve(query: str, k_docs: int = 3, k_mem: int = 3):
    emb = _embed(query)
    docs_res = col_docs.query(query_embeddings=[emb], n_results=k_docs, include=['documents','metadatas','distances'])
    mem_res = col_mem.query(query_embeddings=[emb], n_results=k_mem, include=['documents','metadatas','distances'])

    docs = []
    for docs_list, mets_list, dists_list in zip(docs_res['documents'], docs_res['metadatas'], docs_res['distances']):
        for d,m,dist in zip(docs_list, mets_list, dists_list):
            docs.append({'text': d, 'meta': m, 'distance': dist})

    mems = []
    for docs_list, mets_list, dists_list in zip(mem_res['documents'], mem_res['metadatas'], mem_res['distances']):
        for d,m,dist in zip(docs_list, mets_list, dists_list):
            mems.append({'text': d, 'meta': m, 'distance': dist})

    return {'docs': docs, 'mems': mems}


def build_prompt(system_intro: str, user_query: str, retrieved: dict) -> str:
    parts = [f"SYSTEM: {system_intro}", f"USER QUERY: {user_query}"]
    if retrieved['mems']:
        parts.append('# Relevant Memories:')
        for i,m in enumerate(retrieved['mems']):
            parts.append(f"- ({i}) {m['text']} (meta={m['meta']})")
    if retrieved['docs']:
        parts.append('# Relevant Docs:')
        for i,d in enumerate(retrieved['docs']):
            parts.append(f"- ({i}) {d['text'][:500]}... (meta={d['meta']})")
    parts.append('# Answer: Provide code when needed and cite sources from Relevant Docs. If unsure, say so.')
    return ''.join(parts)
