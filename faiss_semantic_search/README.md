
# FAISS Semantic Search Engine

## Objective
Build a mini semantic search engine using sentence
embeddings and FAISS vector search.

## Technologies Used
- Python
- Sentence Transformers
- FAISS
- NumPy
- all-MiniLM-L6-v2

## Features
- Knowledge base containing 10 customer support sentences.
- Generation of 384-dimensional embeddings.
- L2 normalisation of embeddings.
- FAISS vector indexing using IndexFlatL2.
- Top 3 semantic search results with cosine similarity scores.
- Three predefined test queries.
- Interactive command-line interface.

## Installation

pip install -r requirements.txt

## Execution

python semantic_search.py

Type exit to terminate the program.

## Files
- semantic_search.py: Main implementation.
- reflection.md: Answers to theory questions.
- requirements.txt: Required dependencies.
- README.md: Project documentation.
