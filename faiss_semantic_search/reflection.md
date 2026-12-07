
# FAISS - Reflection Questions

## Q1. What is the difference between IndexFlatL2 and IndexFlatIP? When would you use each?

- IndexFlatL2 measures squared Euclidean distance between vectors.
- A lower distance indicates a better match.
- IndexFlatIP measures the inner product between vectors.
- A higher inner product indicates a better match.

IndexFlatL2 is used for distance-based similarity search.
IndexFlatIP is used for inner-product-based similarity search
and cosine similarity when vectors are normalised.

Both perform exact nearest-neighbour search.

## Q2. Why do we normalise embeddings before adding them to FAISS?

Normalisation converts vectors into unit vectors with a
magnitude of 1.

This removes the influence of vector magnitude and allows
similarity to depend on the direction of the vectors.

For normalised vectors:

Cosine Similarity = 1 - (Squared L2 Distance / 2)

Both knowledge base embeddings and query embeddings
must be normalised.

## Q3. What is Approximate Nearest Neighbour (ANN) search
and why is it acceptable?

ANN search retrieves vectors that are close to the query
without guaranteeing that they are the exact nearest vectors.

It reduces search time and improves scalability when
working with large datasets.

A small reduction in retrieval accuracy is often acceptable
in exchange for faster search performance.

FAISS supports approximate indexes such as IndexIVFFlat
and IndexHNSWFlat.

However, IndexFlatL2 used in this assignment performs
exact nearest-neighbour search.
