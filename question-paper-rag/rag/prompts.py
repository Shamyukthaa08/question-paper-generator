def build_question_prompt(context, qtype, marks, bloom_level):
    return f"""
You are an exam question generator.

Rules:
- Generate ONLY one question
- Do NOT include answers
- Do NOT include explanations
- The question should be suitable for {marks} marks
- Bloom's level: {bloom_level}

Context:
{context}

Question:
"""
