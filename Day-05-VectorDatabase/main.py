
import chromadb
from sentence_transformers import SentenceTransformer

# =====================================
# 1. LOAD EMBEDDING MODEL
# =====================================

print("\nLoading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Model loaded successfully!")


# =====================================
# 2. CREATE PERSISTENT CHROMADB CLIENT
# =====================================

client = chromadb.PersistentClient(
    path="./chroma_db"
)

print("ChromaDB connected!")


# =====================================
# 3. CREATE COLLECTION
# =====================================

collection = client.get_or_create_collection(
    name="learning_resources",
    metadata={"hnsw:space": "cosine"}
)

print("Collection ready!")


# =====================================
# 4. SAMPLE DATA
# =====================================

documents = [
    "I enjoy building web applications.",
    "Python is useful for programming and automation.",
    "Java is popular for backend application development.",
    "Cloud computing provides computing resources over the internet.",
    "Machine learning helps computers learn patterns from data."
]

ids = [
    "doc1",
    "doc2",
    "doc3",
    "doc4",
    "doc5"
]

metadatas = [
    {"category": "web", "topic": "development"},
    {"category": "programming", "topic": "python"},
    {"category": "backend", "topic": "java"},
    {"category": "cloud", "topic": "infrastructure"},
    {"category": "ai", "topic": "machine-learning"}
]


# =====================================
# 5. GENERATE EMBEDDINGS
# =====================================

embeddings = model.encode(documents).tolist()

print("\nEmbeddings generated!")
print("Number of documents:", len(embeddings))
print("Dimensions:", len(embeddings[0]))


# =====================================
# 6. STORE DATA IN CHROMADB
# =====================================

collection.upsert(
    ids=ids,
    documents=documents,
    embeddings=embeddings,
    metadatas=metadatas
)

print("\nDocuments stored successfully!")


# =====================================
# 7. SEMANTIC SEARCH
# =====================================

query = "How can I create software that runs in a browser?"

query_embedding = model.encode([query]).tolist()

results = collection.query(
    query_embeddings=query_embedding,
    n_results=3
)

print("\n========== SEMANTIC SEARCH ==========")
print("Query:", query)

for document, distance, metadata in zip(
    results["documents"][0],
    results["distances"][0],
    results["metadatas"][0]
):
    print("\nDocument:", document)
    print("Cosine distance:", round(distance, 4))
    print("Metadata:", metadata)


# =====================================
# 8. METADATA FILTERING
# =====================================

filtered_results = collection.query(
    query_embeddings=query_embedding,
    n_results=3,
    where={"category": "web"}
)

print("\n========== METADATA FILTERING ==========")
print(filtered_results["documents"])


# =====================================
# 9. RETRIEVE RECORDS BY ID
# =====================================

record = collection.get(
    ids=["doc3"]
)

print("\n========== GET RECORD ==========")
print(record["documents"])


# =====================================
# 10. UPDATE A RECORD
# =====================================

collection.update(
    ids=["doc3"],
    documents=["Java is widely used for enterprise backend systems."],
    embeddings=model.encode([
        "Java is widely used for enterprise backend systems."
    ]).tolist(),
    metadatas=[
        {"category": "backend", "topic": "java"}
    ]
)

print("\nRecord updated successfully!")


# =====================================
# 11. DELETE A RECORD
# =====================================

collection.delete(
    ids=["doc5"]
)

print("Record deleted successfully!")


# =====================================
# 12. CHECK PERSISTENCE
# =====================================

print("\n========== FINAL DATABASE ==========")

final_records = collection.get()

print("Remaining records:", len(final_records["ids"]))
print("Stored IDs:", final_records["ids"])

print("\nPractical completed successfully!")
