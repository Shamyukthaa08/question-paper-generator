from typing import List, Dict, Optional
from dataclasses import dataclass
@dataclass
class QuestionGroup:
    type: str                 # objective | short | brief | long | case
    enabled: bool             # include or exclude this group
    count: int = 0            # number of questions
    marks: int = 0            # marks per question
    difficulty: str = ""      # easy | medium | hard
    subtypes: Optional[List[str]] = None  # mcq, choose_best etc (only for objective)

@dataclass
class ExamBlueprint:
    question_groups: List[QuestionGroup]


def get_default_blueprint() -> ExamBlueprint:
    return ExamBlueprint(
        question_groups=[
            QuestionGroup(
                type="objective",
                enabled=True,
                count=1,
                marks=1,
                difficulty="easy",
                subtypes=["mcq"]
            ),
            QuestionGroup(
                type="short",
                enabled=True,
                count=1,
                marks=2,
                difficulty="easy"
            ),
            QuestionGroup(
                type="brief",
                enabled=True,
                count=1,
                marks=4,
                difficulty="medium"
            ),
            QuestionGroup(
                type="long",
                enabled=True,
                count=1,
                marks=8,
                difficulty="hard"
            ),
            QuestionGroup(
                type="case",
                enabled=True,
                count=1,
                marks=10,
                difficulty="hard"
            )
        ]
    )

def validate_blueprint(blueprint: ExamBlueprint):
    for group in blueprint.question_groups:
        if not group.enabled:
            continue

        if group.count <= 0:
            raise ValueError(f"{group.type} has invalid count")

        if group.marks <= 0:
            raise ValueError(f"{group.type} has invalid marks")

        if group.type == "objective" and not group.subtypes:
            raise ValueError("Objective questions need subtypes")
