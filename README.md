# AI Compliance & Security Toolkit

This repository contains a collection of scripts focusing on two main areas:
1. **AI-Driven Document Analysis**: Using local LLMs (Ollama/Gemma) and Vector Databases (ChromaDB) for RAG-style compliance checking.
2. **Security & CTF Automation**: Scripts for solving web challenges, JWT forgery, and exploitation.

## 📂 Structure

### 🤖 AI & Compliance
- `phase1_preprocess.py`: Loads, cleans, and analyzes policy documents using Gemma 3.
- `embed_and_store.py`: Generates embeddings via Ollama and stores them in a local ChromaDB instance.
- `test_chroma.py`: Basic verification for ChromaDB persistence.
- `phase1/gemma_phase1_test.py`: Connectivity check for the local Ollama instance.

### 🔐 Security & CTF Solvers
- `nitro.py`: Automates a web task requiring scraping, string manipulation, and timed form submission.
- `orbit.py`: Exploits an SSTI vulnerability using JWT forgery and checksum bypass.
- `forge_token.py`: Generates signed JWTs using a known secret key.

## 🚀 Setup

### Prerequisites
- **Python 3.8+**
- **Ollama**: Installed and running locally.
- **Model**: Pull the required model:
  ```bash
  ollama pull gemma3:4b
Installation
Install the required Python packages:
code
Bash
pip install ollama chromadb requests beautifulsoup4 pyjwt
(See phase1/requirements.txt for specific Phase 1 dependencies)
📖 Usage
Running the AI Analysis
Ensure your policy text files are in data/ or docs/.
Run the preprocessor:
code
Bash
python phase1_preprocess.py
Embed and store documents:
code
Bash
python embed_and_store.py
