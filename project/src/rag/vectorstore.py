import chromadb

def create_vectorstore():
    client = chromadb.Client()
    return client.create_collection("rag_store")

def add_to_store(store, chunks, embeddings):
    ids = [f"id_{i}" for i in range(len(chunks))]
    store.add(documents=chunks, embeddings=embeddings, ids=ids)
