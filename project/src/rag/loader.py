import os

def load_documents(path):
    docs = []
    for file in os.listdir(path):
        full = os.path.join(path, file)
        if os.path.isfile(full) and full.endswith(".txt"):
            with open(full, "r", encoding="utf-8") as f:
                docs.append(f.read())
    return docs
