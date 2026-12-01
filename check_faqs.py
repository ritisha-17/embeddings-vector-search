import json

with open("faqs.json", "r") as file:
    faqs = json.load(file)

print("Total FAQs:", len(faqs))
print("First FAQ:", faqs[0])
