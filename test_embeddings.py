
from sentence_transformers import SentenceTransformer
from sentence_transformers import util

model = SentenceTransformer("all-MiniLM-L6-v2")

a = model.encode("What is the college fee?")
b = model.encode("How much should I pay for college?")

score = util.cos_sim(a, b)

print("Similarity:", score.item())
