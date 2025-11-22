# phase1_preprocess.py
import os
from pathlib import Path
from ollama import chat

# Folder containing policy documents
DATA_DIR = Path("data")

def load_data():
    docs = []
    for file in DATA_DIR.glob("*.txt"):
        with open(file, "r", encoding="utf-8") as f:
            docs.append(f.read())
    return docs

def clean_text(text: str) -> str:
    import re
    # Remove emails, phone numbers, and extra spaces
    text = re.sub(r'\S+@\S+', '[EMAIL]', text)
    text = re.sub(r'\b\d{10}\b', '[PHONE]', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def chunk_text(text, max_len=500):
    words = text.split()
    for i in range(0, len(words), max_len):
        yield " ".join(words[i:i + max_len])

def analyze_with_gemma(chunk):
    response = chat(model='gemma3:4b', messages=[
        {"role": "system", "content": "You are a compliance auditor specialized in GDPR and risk management."},
        {"role": "user", "content": f"Analyze this policy text for GDPR compliance:\n\n{chunk}"}
    ])
    return response["message"]["content"]

def main():
    print("[1/3] Loading data...")
    docs = load_data()

    print(f"Loaded {len(docs)} document(s). Cleaning text...")
    cleaned_docs = [clean_text(d) for d in docs]

    for i, doc in enumerate(cleaned_docs):
        print(f"\n[Doc {i+1}] Processing chunks...\n")
        for j, chunk in enumerate(chunk_text(doc)):
            print(f"→ Chunk {j+1}: Sending to Gemma...")
            analysis = analyze_with_gemma(chunk)
            print(f"\n🧩 Gemma Response:\n{analysis}\n{'-'*60}")

if __name__ == "__main__":
    main()
