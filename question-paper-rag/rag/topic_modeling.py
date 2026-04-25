from sklearn.cluster import KMeans

def cluster_embeddings(embeddings, n_topics=8):
    """
    embeddings: list of embedding vectors
    returns: list of topic_ids (ints)
    """
    kmeans = KMeans(
        n_clusters=n_topics,
        random_state=42,
        n_init="auto"
    )
    return kmeans.fit_predict(embeddings)


