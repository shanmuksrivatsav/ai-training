# FAQ Assistant using RAG

## Overview
A Retrieval-Augmented Generation (RAG) based FAQ assistant for an online shopping platform that retrieves relevant information and generates context-based answers.

## Technologies Used
- Python
- ChromaDB
- Sentence Transformers (all-MiniLM-L6-v2)
- Hugging Face Transformers (FLAN-T5)
- PyTorch
- Jupyter Notebook

## Features
- Knowledge base containing 15 FAQs.
- Semantic search using vector embeddings.
- Context-based answer generation.
- Unavailable information handling using a cosine distance threshold of 0.65.
- Input normalization for consistent responses.
- Interactive question-answering system.

## Workflow
1. Create the FAQ dataset.
2. Generate vector embeddings.
3. Store embeddings in ChromaDB.
4. Accept and normalize user questions.
5. Retrieve the most relevant FAQ.
6. Generate responses using FLAN-T5.

## Execution
Install the dependencies from requirements.txt, open assignment.ipynb and execute the cells sequentially.

## Conclusion
The assistant successfully retrieves relevant FAQs, generates context-based responses and handles unsupported questions during testing.