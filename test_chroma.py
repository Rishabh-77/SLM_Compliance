import chromadb

# Initialize Chroma client (persistent local database)
client = chromadb.PersistentClient(path="./chroma_data")

# Create or get a collection (like a table)
collection = client.get_or_create_collection("test_collection")

# Add sample data (document + embedding)
collection.add(
    ids=["1"],
    documents=["Data privacy ensures personal information is protected."],
    metadatas=[{"source": "test"}],
    embeddings=[[0.1, 0.2, 0.3, 0.4, 0.5]]
)

# Query similar vectors
results = collection.query(
    query_embeddings=[[0.1, 0.2, 0.3, 0.4, 0.5]],
    n_results=1
)

print(results)
