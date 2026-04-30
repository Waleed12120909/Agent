import os
import litellm
from rag.loader import load_documents
from rag.splitter import split_text
from rag.embedder import embed_text
from rag.vectorstore import create_vectorstore, add_to_store
from rag.retriever import retrieve

class OrchestratorAgent:
    def __init__(self, llm=None, tool_registry=None):
        self.llm = llm
        self.tool_registry = tool_registry
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        self.store = create_vectorstore()

        # Observability
        os.environ["LITELLM_LOG"] = "DEBUG"

        self._prepare_rag()

    def _prepare_rag(self):
        docs = load_documents("docs")
        chunks = []
        for d in docs:
            chunks.extend(split_text(d))

        embeddings = embed_text(chunks, self.api_key)
        add_to_store(self.store, chunks, embeddings)

    def _embed_query(self, query):
        e = litellm.embedding(
            model="openrouter/openai/text-embedding-3-small",
            api_key=self.api_key,
            input=query
        )
        return e["data"][0]["embedding"]

    def run(self, query):
        print("\n--- RAG PIPELINE START ---")
        print("User Query:", query)

        q_emb = self._embed_query(query)
        context = retrieve(self.store, q_emb)

        print("Retrieved Context:", context)
        print("--- RAG PIPELINE END ---\n")

        rag_prompt = """
You are an AI assistant operating under a strict Retrieval-Augmented Generation (RAG) framework.

Rules:
1. Use ONLY the information found in the retrieved context.
2. Do NOT rely on prior knowledge, assumptions, or external facts.
3. If the context does not contain enough information to answer, say:
   "The provided documents do not contain enough information to answer this question."
4. Summarize and synthesize the information clearly and accurately.
5. Present the final answer in clean, structured English.
6. ALWAYS include a "Sources" section listing the exact chunks or document IDs used.
7. Do NOT mention the word “context” in the final answer.
8. If the context contains conflicting information, choose the clearest source and explain why.
"""

        messages = [
            {"role": "system", "content": rag_prompt},
            {"role": "user", "content": f"Retrieved Context:\n{context}\n\nUser Question: {query}"}
        ]

        if self.llm:
            return self.llm(messages)

        response = litellm.completion(
            model="openrouter/meta-llama/llama-3.1-8b-instruct:free",
            api_key=self.api_key,
            messages=messages
        )

        return response["choices"][0]["message"]["content"]
