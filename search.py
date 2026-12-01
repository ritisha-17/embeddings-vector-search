
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to existing Qdrant database
client = QdrantClient(path="./qdrant_data")

# Take user question
query = input("Enter your question: ")

# Convert question into embedding
query_vector = model.encode(query).tolist()

# Search for top 3 matching FAQs
results = client.query_points(
    collection_name="college_faqs",
    query=query_vector,
    limit=3
).points

# Display results
print("\nTop 3 Matching FAQs:\n")

for result in results:
    print("FAQ ID:", result.id)
    print("Question:", result.payload["question"])
    print("Answer:", result.payload["answer"])
    print("Similarity:", round(result.score, 4))
    print("-------------------------")

client.close()
