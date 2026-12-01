# FAQ Semantic Search Using Embeddings and Qdrant

## Project Overview
This project implements a semantic search system that finds relevant college FAQs based on the meaning of a user's question rather than exact keyword matching.

It uses Sentence Transformers to convert questions into numerical embeddings and Qdrant to store and retrieve similar vectors.

## Technologies Used
- Python
- Sentence Transformers
- all-MiniLM-L6-v2
- Qdrant Vector Database
- Cosine Similarity

## Features
- Stores 50 college-related FAQs.
- Converts FAQ questions into vector embeddings.
- Stores embeddings in a local Qdrant database.
- Accepts user queries and retrieves the top 3 matching FAQs.
- Evaluates search performance using Hit-rate@3.

## Project Structure
```text
embeddings-vector-search/
│
├── faqs.json
├── test_embeddings.py
├── check_faqs.py
├── embed.py
├── search.py
├── evaluate.py
├── .gitignore
└── README.md
```

## Setup and Installation

1. Clone the repository:
```bash
git clone https://github.com/ritisha-17/embeddings-vector-search.git
```

2. Open the project folder:
```bash
cd embeddings-vector-search
```

3. Create and activate a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate
```

4. Install the required packages:
```bash
pip install sentence-transformers qdrant-client
```

## How to Run

**Step 1: Check the FAQ dataset**
```bash
python check_faqs.py
```

**Step 2: Generate and store embeddings**
```bash
python embed.py
```

**Step 3: Search FAQs**
```bash
python search.py
```

**Step 4: Evaluate search performance**
```bash
python evaluate.py
```

## Evaluation

The system was tested using 10 questions with expected FAQ

## Project Status
Completed successfully. The semantic search system achieved a 90% hit-rate@3 across 10 test queries.