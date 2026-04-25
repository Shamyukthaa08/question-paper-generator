from rag.vector_store import retrieve_by_topic
from rag.prompts import build_question_prompt
from rag.generator import generate_question  # your existing LLM call

def generate_questions(allocation, blueprint):
    """
    allocation: dict from Step 4
    blueprint: ExamBlueprint

    returns:
    dict {
        question_type: [question1, question2, ...]
    }
    """

    generated = {}

    for group in blueprint.question_groups:
        if not group.enabled:
            continue

        qtype = group.type
        generated[qtype] = []

        topic_ids = allocation.get(qtype, [])

        for i in range(group.count):
            topic_id = topic_ids[i % len(topic_ids)]

            chunks = retrieve_by_topic(topic_id, k=3)
            context = "\n".join(chunks)

            prompt = build_question_prompt(
                context=context,
                qtype=qtype,
                marks=group.marks,
                bloom_level=group.difficulty
            )

            question = generate_question(
                context=context,
                instruction=f"Generate a {group.marks} mark {qtype} question"
            )

            generated[qtype].append(question)

    return generated
