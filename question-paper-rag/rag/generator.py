# from transformers import AutoTokenizer, AutoModelForCausalLM

# MODEL_NAME = "microsoft/phi-2"

# tokenizer = None
# model = None

# def load_model():
#     global tokenizer, model
#     if tokenizer is None or model is None:
#         print("✅ Loading model:", MODEL_NAME)
#         tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
#         model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)

# def generate_question(context, instruction):
#     load_model()

#     prompt = f"""
# You are an exam question generator.

# Rules:
# - Generate ONLY one question
# - Do NOT add answers
# - Do NOT add explanations

# Context:
# {context}

# Instruction:
# {instruction}

# Question:
# """

#     inputs = tokenizer(prompt, return_tensors="pt")
#     outputs = model.generate(
#         **inputs,
#         max_new_tokens=40,
#         do_sample=False
#     )

#     return tokenizer.decode(outputs[0], skip_special_tokens=True)


import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2"

def generate_question(context, instruction):
    prompt = f"""
You are an exam question generator.

Rules:
- Generate ONLY one question
- Do NOT add answers
- Do NOT add explanations

Context:
{context}

Instruction:
{instruction}

Question:
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"].strip()
