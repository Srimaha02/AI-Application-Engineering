# Vector Search Lab 🔍

A hands-on project exploring **Vector Databases, Embeddings, and Semantic Search** using Python, Sentence Transformers, and ChromaDB.

This project is part of my **One Concept a Day – Day 5** learning journey.

Medium blog: https://medium.com/@srim7854/vector-databases-explained-from-embeddings-to-semantic-search-with-chromadb-2963560c3ec8
Linkedin Post: https://lnkd.in/p/g9KSjqQv

## 🎯 Project Objective

Understand how vector databases store embeddings and retrieve semantically similar information.

The project demonstrates how to:
- Generate text embeddings.
- Store vectors with IDs, documents, and metadata.
- Perform semantic similarity search.
- Retrieve Top-K results.
- Apply metadata filtering.
- Perform CRUD operations.
- Persist data across application restarts.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Sentence Transformers | Generate text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Vector storage and similarity search |

## 📁 Project Structure

```text
vector-search-lab/
│
├── main.py
├── requirements.txt
├── README.md
├── chroma_db/
└── venv/
```

**Note:** `chroma_db/` is automatically created when the application runs. The virtual environment and database files are not required to be uploaded to GitHub.

## ⚙️ Setup and Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd vector-search-lab
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

The embedding model is downloaded automatically during the first execution.

## 🧠 Embedding Model

This project uses `all-MiniLM-L6-v2` from Sentence Transformers.

- Embedding dimension: 384
- Input: Text sentences
- Output: Numerical vector representations

The model converts both stored documents and search queries into embeddings so that they can be compared in the same vector space.

## 🗄️ ChromaDB Implementation

A persistent ChromaDB client is created using:

```python
client = chromadb.PersistentClient(
    path="./chroma_db"
)
```

A collection named `learning_resources` stores the records.

Each record contains:

- **ID:** Unique identifier.
- **Document:** Original text.
- **Embedding:** Numerical representation.
- **Metadata:** Additional information such as category and topic.

Cosine distance is configured for similarity search.

## 🔍 Features Implemented

### 1. Embedding Generation

Converts sample text documents into 384-dimensional vectors using Sentence Transformers.

### 2. Vector Storage

Stores embeddings, IDs, documents, and metadata in a ChromaDB collection using `upsert()`.

### 3. Semantic Search

Searches using a query with different wording from the stored documents.

Example query:

```text
How can I create software that runs in a browser?
```

The system converts the query into an embedding and retrieves the nearest stored documents.

### 4. Top-K Retrieval

Uses:

```python
n_results=3
```

to retrieve the three nearest results.

### 5. Metadata Filtering

Filters search results using metadata conditions.

Example:

```python
where={"category": "web"}
```

### 6. CRUD Operations

| Operation | ChromaDB Method |
|---|---|
| Create | `add()` / `upsert()` |
| Read | `get()` |
| Search | `query()` |
| Update | `update()` |
| Delete | `delete()` |

### 7. Persistent Storage

Uses `PersistentClient` to retain stored records across application restarts.

## 📚 Concepts Explored

- Vector databases and semantic search
- Embeddings and vector dimensions
- Cosine similarity and distance
- Euclidean distance
- Dot product
- K-Nearest Neighbours (KNN)
- Exact vs Approximate Nearest Neighbour Search
- Brute-force search
- IVF and HNSW indexing
- Top-K retrieval
- Precision and Recall
- Recall@K and Precision@K
- Speed vs accuracy trade-offs
- Metadata filtering
- Vector storage and CRUD operations
- Persistent vs in-memory storage

## 🧪 Key Learning Outcomes

Through this implementation, I explored how:

1. Text is converted into numerical embeddings.
2. Embeddings are stored alongside documents and metadata.
3. Semantic search retrieves relevant content beyond exact keyword matching.
4. Metadata filters can restrict the search results.
5. Persistent storage retains data across restarts.
6. Different vector database tools serve different application requirements.

## 🚀 Future Learning

Some advanced topics planned for further exploration:

- Hybrid Search
- Chunking and Overlap
- Reranking
- Vector Databases in RAG
- Distributed Vector Search
- Scalability and Performance Optimization

## 📖 Learning Resources

- [ChromaDB Documentation](https://docs.trychroma.com/)
- [Sentence Transformers Documentation](https://sbert.net/)
- [FAISS GitHub](https://github.com/facebookresearch/faiss)
- [Pinecone Documentation](https://docs.pinecone.io/)
- [Qdrant Documentation](https://qdrant.tech/documentation/)

---

**Part of my One Concept a Day learning series.**

Learning, experimenting, and building one concept at a time! 🚀
