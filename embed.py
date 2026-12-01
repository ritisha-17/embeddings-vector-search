
import json
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient, models

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to local Qdrant database
client = QdrantClient(path="./qdrant_data")

# Create collection
collection_name = "college_faqs"

client.recreate_collection(
    collection_name=collection_name,
    vectors_config=models.VectorParams(
        size=384,
        distance=models.Distance.COSINE
    )
)

# Read FAQs
with open("faqs.json", "r") as file:
    faqs = json.load(file)

# Convert questions into embeddings
questions = [faq["question"] for faq in faqs]
embeddings = model.encode(questions)

# Store vectors and FAQ details
points = []

for i, faq in enumerate(faqs):
    points.append(
        models.PointStruct(
            id=faq["id"],
            vector=embeddings[i].tolist(),
            payload={
                "question": faq["question"],
                "answer": faq["answer"]
            }
        )
    )

client.upsert(
    collection_name=collection_name,
    points=points
)

print("Total FAQs embedded:", len(points))
print("Successfully stored in Qdrant!")
client.close()
