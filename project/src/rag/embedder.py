import os
import litellm

def embed_text(texts, api_key: str):
    os.environ["OPENROUTER_API_KEY"] = api_key

    if isinstance(texts, str):
        texts = [texts]

    embeddings = []
    for t in texts:
        e = litellm.embedding(
            model="openrouter/openai/text-embedding-3-small",
            input=t
        )
        embeddings.append(e["data"][0]["embedding"])

    return embeddings
