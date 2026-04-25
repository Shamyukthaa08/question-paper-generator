import chromadb
from rag.embeddings import embed_texts
from rag.topic_modeling import cluster_embeddings


chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection("content_docs")

def add_documents(chunks):
    embeddings = embed_texts(chunks)

    # NEW: cluster embeddings to get topic IDs
    topic_ids = cluster_embeddings(
        embeddings,
        n_topics=8
    )

    # NEW: attach topic_id as metadata
    metadatas = [
        {"topic_id": int(topic_ids[i])}
        for i in range(len(chunks))
    ]

    ids = [f"doc_{i}" for i in range(len(chunks))]

    collection.add(
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas,
        ids=ids
    )
def get_topic_importance():
    """
    Returns a dictionary:
    { topic_id: number_of_chunks }
    """
    data = collection.get(include=["metadatas"])

    topic_counts = {}

    for meta in data["metadatas"]:
        topic_id = meta["topic_id"]
        topic_counts[topic_id] = topic_counts.get(topic_id, 0) + 1

    return topic_counts


def retrieve_by_topic(topic_id, k=3):
    # Dummy semantic query to satisfy Chroma
    query_embedding = embed_texts(["topic query"])

    results = collection.query(
        query_embeddings=query_embedding,
        where={"topic_id": topic_id},
        n_results=k
    )

    return results["documents"][0]

def retrieve(query, k=3):
    query_embedding = embed_texts([query])
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=k
    )
    return results["documents"][0]
