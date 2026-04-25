# from fastapi import FastAPI, UploadFile, File
# import os

# from pdf_utils.extract_text import extract_text_from_pdf
# from rag.vector_store import add_documents, retrieve
# from rag.generator import generate_question

# app = FastAPI()

# os.makedirs("uploads/content", exist_ok=True)

# @app.post("/upload-content-pdf")
# async def upload_content_pdf(file: UploadFile = File(...)):
#     path = f"uploads/content/{file.filename}"

#     with open(path, "wb") as f:
#         f.write(await file.read())

#     text = extract_text_from_pdf(path)
#     chunks = [text[i:i+800] for i in range(0, len(text), 800)]
#     add_documents(chunks)

#     return {"message": "Content PDF indexed successfully"}

# @app.post("/generate-question")
# def generate():
#     retrieved_chunks = retrieve("important concepts")
#     context = "\n".join(retrieved_chunks)

#     question = generate_question(
#         context=context,
#         instruction="Generate a 5 mark question"
#     )
#     return {"question": question}

from fastapi import FastAPI, UploadFile, File
import os

from pdf_utils.extract_text import extract_text_from_pdf
from rag.vector_store import add_documents, get_topic_importance
from rag.exam_blueprint import get_default_blueprint, validate_blueprint
from rag.topic_allocator import allocate_topics
# from rag.question_generator import generate_questions
# from rag.paper_formatter import format_question_paper
from rag.vector_store import retrieve_by_topic
from rag.master_prompt import build_master_prompt
from rag.single_call_generator import generate_full_paper_single_call


app = FastAPI()

os.makedirs("uploads/content", exist_ok=True)

# -------------------------------
# 1. Upload & index syllabus PDF
# -------------------------------
@app.post("/upload-content-pdf")
async def upload_content_pdf(file: UploadFile = File(...)):
    path = f"uploads/content/{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    text = extract_text_from_pdf(path)
    chunks = [text[i:i+800] for i in range(0, len(text), 800)]

    add_documents(chunks)

    return {
        "message": "Syllabus indexed successfully",
        "chunks_added": len(chunks)
    }

# -------------------------------
# 2. Generate FULL question paper
# -------------------------------
@app.post("/generate-paper")
def generate_paper():
    # Step 1: topic importance
    topic_importance = get_topic_importance()
    if not topic_importance:
        return {"error": "No syllabus indexed yet"}

    # Step 2: blueprint
    blueprint = get_default_blueprint()
    validate_blueprint(blueprint)

    # Step 3: topic allocation
    allocation = allocate_topics(topic_importance, blueprint)

    # Step 4: retrieve context PER SECTION
    section_contexts = {}

    for group in blueprint.question_groups:
        if not group.enabled:
            continue

        qtype = group.type
        topic_id = allocation[qtype][0]   # count = 1 in your blueprint

        chunks = retrieve_by_topic(topic_id, k=3)
        context = "\n".join(chunks)

        section_contexts[qtype] = {
            "context": context,
            "count": group.count,
            "marks": group.marks,
            "bloom": group.difficulty
        }

    # Step 5: build ONE master prompt
    master_prompt = build_master_prompt(section_contexts, blueprint)

    # Step 6: ONE LLM CALL
    paper = generate_full_paper_single_call(master_prompt)

    return {"question_paper": paper}
