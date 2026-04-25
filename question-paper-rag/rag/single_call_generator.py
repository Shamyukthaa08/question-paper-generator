from rag.generator import generate_question

def generate_full_paper_single_call(prompt):
    """
    Calls LLM ONCE and returns full paper text
    """
    return generate_question(
        context="",
        instruction=prompt
    )
