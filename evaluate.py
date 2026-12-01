
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

model = SentenceTransformer("all-MiniLM-L6-v2")
client = QdrantClient(path="./qdrant_data")

# Test questions with expected FAQ IDs
tests = [
    ("How much should I pay for college?", 1),
    ("I need permission to be absent. How?", 4),
    ("When will my exams begin?", 7),
    ("I lost my student identity card.", 11),
    ("I need proof that I study here.", 13),
    ("Can I take books home from the library?", 18),
    ("Where is the yearly academic schedule?", 25),
    ("I forgot my student login password.", 37),
    ("Where can I download payment proof?", 40),
    ("I want details about joining the college.", 50)
]

successful = 0

for question, expected_id in tests:

    vector = model.encode(question).tolist()

    results = client.query_points(
        collection_name="college_faqs",
        query=vector,
        limit=3
    ).points

    result_ids = [point.id for point in results]

    hit = expected_id in result_ids

    if hit:
        successful += 1

    print("\nQuestion:", question)
    print("Expected FAQ ID:", expected_id)
    print("Top 3 IDs:", result_ids)
    print("Result:", "HIT" if hit else "MISS")

# Calculate hit-rate@3
hit_rate = (successful / len(tests)) * 100

print("\n-------------------------")
print("Successful queries:", successful, "/", len(tests))
print("Hit-rate@3:", hit_rate, "%")
print("-------------------------")

client.close()
