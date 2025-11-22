import ollama

# -------------------------
# Phase 1: Model Sanity Check
# -------------------------

def test_model():
    print("\n[1/2] Checking Ollama ↔ Gemma connection...")
    try:
        response = ollama.chat(model='gemma3:4b', messages=[
            {'role': 'user', 'content': 'Explain what data privacy means in simple terms.'}
        ])
        print("\n✅ Model Response:\n")
        print(response['message']['content'])
        print("\n[✔] Ollama model test passed!")
    except Exception as e:
        print("\n❌ Ollama model test failed.")
        print("Error details:", e)
        print("Make sure Ollama is running and Gemma:4b-it is installed (run `ollama run gemma3:4b`).")

if __name__ == "__main__":
    test_model()
