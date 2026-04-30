def retrieve(store, query_embedding, top_k=3):
    results = store.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )
    return results["documents"][0]
