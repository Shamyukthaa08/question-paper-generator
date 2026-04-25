def allocate_topics(topic_importance, blueprint):
    """
    topic_importance: dict {topic_id: chunk_count}
    blueprint: ExamBlueprint

    returns:
    dict {
        question_type: [topic_id, topic_id, ...]
    }
    """

    # Sort topics by importance (descending)
    sorted_topics = sorted(
        topic_importance.items(),
        key=lambda x: x[1],
        reverse=True
    )

    topic_ids_sorted = [t[0] for t in sorted_topics]

    allocation = {}

    for group in blueprint.question_groups:
        if not group.enabled:
            continue

        qtype = group.type
        count = group.count

        if qtype == "objective":
            # Spread across all topics
            allocation[qtype] = topic_ids_sorted[:count]

        elif qtype == "short":
            allocation[qtype] = topic_ids_sorted[:count]

        elif qtype == "brief":
            mid = max(1, len(topic_ids_sorted) // 2)
            allocation[qtype] = topic_ids_sorted[:mid][:count]

        elif qtype == "long":
            top_n = max(1, len(topic_ids_sorted) // 3)
            allocation[qtype] = topic_ids_sorted[:top_n][:count]

        elif qtype == "case":
            allocation[qtype] = topic_ids_sorted[:1]

    return allocation
