# Embedding Playground – Understanding Semantic Similarity

A beginner-friendly, hands-on exploration of text embeddings and semantic search using Python and Sentence Transformers.

This project demonstrates how sentences are converted into numerical vectors and how their semantic relationships can be compared using cosine similarity.

Medium blog: https://medium.com/@srim7854/understanding-embeddings-9b2a1893b66f?sharedUserId=srim7854
Linkedin Post: https://lnkd.in/p/gjGgugQC
## 📌 About the Project

Traditional keyword-based search looks for matching words. But what happens when two sentences have similar meanings but use completely different words?

This is where **Embeddings** become useful.

In this practical, I experimented with the `all-MiniLM-L6-v2` model to:
- Convert text into numerical embedding vectors.
- Generate sentence embeddings.
- Compare query and sentence embeddings.
- Calculate cosine similarity.
- Retrieve relevant sentences based on meaning rather than exact keyword matches.

## 🎯 What I Learned

### 1. Understanding Embeddings
- What embeddings are and why they are needed.
- Token IDs vs Embedding Vectors.
- Word embeddings vs Sentence embeddings.
- How embedding representations evolved.

### 2. Vector Representations
- Understanding vector dimensions.
- Why dimensions matter.
- How numerical vectors represent relationships.
- Why vectors from incompatible embedding spaces cannot be directly compared.

### 3. Measuring Similarity
- Cosine Similarity.
- Dot Product.
- Vector Magnitude.
- Euclidean Distance.
- Understanding similarity scores.

### 4. How Embeddings Work Internally
- Tokenization.
- Token ID generation.
- Embedding lookup.
- Transformer layers.
- Pooling.
- Normalization.

### 5. Embeddings in Real-World AI Applications
- Semantic Search.
- Dense and Sparse Retrieval.
- Hybrid Search.
- Vector Databases.
- Approximate Nearest Neighbour (ANN).
- Chunking and Reranking.
- Retrieval-Augmented Generation (RAG).

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Implementation |
| Sentence Transformers | Generating sentence embeddings |
| all-MiniLM-L6-v2 | Pre-trained embedding model |
| Scikit-learn | Cosine similarity calculation |

## ⚙️ How It Works

The practical follows this workflow:

```text
Input Query
    |
    v
Sentence Transformer Model
    |
    v
Generate Embedding Vectors
    |
    v
Calculate Cosine Similarity
    |
    v
Compare with Candidate Sentences
    |
    v
Sort by Similarity Score
    |
    v
Display Relevant Results
```

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- pip

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd embedding-playground
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install sentence-transformers scikit-learn
```

### 4. Run the Practical

```bash
python main.py
```

The model will be downloaded when it is first loaded, so the initial execution may take longer.

## 🧪 Practical Experiment

**Embedding Model:** `all-MiniLM-L6-v2`

**Input Query:**

```text
I want to learn coding and build software application
```

**Output:**

| Retrieved Sentence | Cosine Similarity |
|---|---:|
| I enjoy building web applications. | 0.5123 |
| I love learning Python programming. | 0.4919 |
| Java is a popular backend programming language. | 0.4086 |

### Understanding the Results

- **0.5123:** Building web applications is closely related to building software applications.
- **0.4919:** Learning Python programming is related to the coding aspect of the query.
- **0.4086:** Java backend development is also relevant, but has a more specific focus.

The model generates 384-dimensional vectors and compares them using cosine similarity.

**Important:** A cosine similarity score of `0.5123` does not mean 51.23% semantic similarity. It is a numerical score used to compare vector directions.

## 💡 Key Takeaways

1. Token IDs and embedding vectors are different.
2. Embeddings represent text as numerical vectors.
3. Similar meanings can have similar vector representations even when exact words differ.
4. Vector dimensions represent learned numerical features, not individually defined human concepts.
5. Cosine similarity compares vector directions.
6. Embeddings are a fundamental component of semantic search and RAG applications.
7. A high similarity score does not automatically guarantee that a retrieved result is relevant.

## 📚 Learning Resources

- **Medium Article:** [Understanding Embeddings: From Basic Concepts to Advanced Retrieval Systems](https://medium.com/@srim7854/understanding-embeddings-9b2a1893b66f)
- **Sentence Transformers:** https://www.sbert.net/
- **Hugging Face Model:** https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- **Scikit-learn:** https://scikit-learn.org/

## 🌱 Learning Journey

This repository is part of my **One Concept a Day** learning journey, where I explore AI and LLM concepts through theoretical understanding and small hands-on experiments.

The goal is not just to learn what a concept means, but also to understand how it works and where it is used in real-world applications.

*Still learning, experimenting, and building one concept at a time.*
