def format_question_paper(generated_questions, blueprint):
    """
    generated_questions: dict from Step 5
    blueprint: ExamBlueprint

    returns: formatted question paper (string)
    """

    paper = []
    question_number = 1

    for group in blueprint.question_groups:
        if not group.enabled:
            continue

        qtype = group.type
        questions = generated_questions.get(qtype, [])

        if not questions:
            continue

        section_title = qtype.upper()
        section_header = (
            f"\nSECTION {section_title} "
            f"({group.marks} × {len(questions)} = {group.marks * len(questions)} marks)\n"
        )

        paper.append(section_header)

        for q in questions:
            paper.append(f"{question_number}. {q.strip()}")
            question_number += 1

    return "\n".join(paper)
