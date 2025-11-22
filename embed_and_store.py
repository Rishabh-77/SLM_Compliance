import os
import chromadb
from chromadb import PersistentClient
import json
import subprocess

# -------------------------
# CONFIGURATION
# -------------------------
CHROMA_PATH = "./chroma_data"
DOCS_PATH = "./docs"  # folder containing your policy/compliance text files
COLLECTION_NAME = "compliance_docs"

# Initialize local Chroma
client = PersistentClient(path=CHROMA_PATH)
collection = client.get_or_create_collection(COLLECTION_NAME)

def get_embedding_from_gemma(text: str):
    """
    Uses local Ollama (Gemma3:4B) to generate embedding for a given text.
    """
    prompt = f"Embed this text for semantic search:\n\n{text.strip()}"
    result = subprocess.run(
        ["ollama", "embed", "-m", "gemma3:4b"],
        input=prompt.encode("utf-8"),
        capture_output=True
    )
    output = result.stdout.decode("utf-8").strip()
    try:
        data = json.loads(output)
        return data["embedding"]
    except Exception as e:
        print("Error parsing embedding:", e)
        print("Raw output:", output)
        return None

def load_documents():
    docs = []
    for filename in os.listdir(DOCS_PATH):
        if filename.endswith(".txt"):
            with open(os.path.join(DOCS_PATH, filename), "r", encoding="utf-8") as f:
                docs.append({"id": filename, "text": f.read(), "source": filename})
    return docs

def main():
    print("[1/3] Loading documents...")
    docs = load_documents()
    print(f"Loaded {len(docs)} document(s).")

    for i, doc in enumerate(docs, start=1):
        print(f"\n[Doc {i}] Processing: {doc['source']}")
        embedding = get_embedding_from_gemma(doc["text"])
        if embedding:
            collection.add(
                ids=[doc["id"]],
                documents=[doc["text"]],
                metadatas=[{"source": doc["source"]}],
                embeddings=[embedding]
            )
            print(f"✅ Stored '{doc['source']}' in Chroma.")
        else:
            print(f"⚠️ Skipped '{doc['source']}' due to missing embedding.")

    print("\n[3/3] ✅ Embedding phase complete.")
    print(f"Stored in collection: {COLLECTION_NAME}")

if __name__ == "__main__":
    main()
