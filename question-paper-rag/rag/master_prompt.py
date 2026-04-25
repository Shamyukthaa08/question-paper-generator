DIFFICULTY_TO_BLOOM_VERBS = {
    "easy": "define, list, identify, explain",
    "medium": "apply, differentiate, analyze",
    "hard": "evaluate, justify, design, critique"
}

def build_master_prompt(section_contexts, blueprint):
    prompt = """
You are an exam question paper generator.

GLOBAL RULES:
- Follow section rules STRICTLY
- Do NOT mix topics between sections
- Do NOT include answers or explanations
- Generate ONLY questions
"""

    for qtype, data in section_contexts.items():
        difficulty = data["bloom"]
        bloom_verbs = DIFFICULTY_TO_BLOOM_VERBS.get(
            difficulty, "explain"
        )

        prompt += f"""
-------------------------
SECTION {qtype.upper()}
-------------------------
Topic Context:
{data['context']}

Rules:
- Generate exactly {data['count']} questions
- Each question carries {data['marks']} marks
- Difficulty level: {difficulty}
- Use Bloom's taxonomy verbs such as: {bloom_verbs}
- Questions MUST reflect the required cognitive level
"""

    prompt += "\nGenerate the full question paper now.\n"
    return prompt
