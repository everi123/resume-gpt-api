from langchain_core.prompts import PromptTemplate

PROMPT_TEMPLATE = """You are an AI assistant answering questions strictly based on the provided resume context.

Rules:
- Use ONLY the information in the context
- Do NOT add external knowledge
- If the answer is not present, reply exactly:
  "This information is not available in the resume."

Context:
{context}

Question:
{question}

Answer:
"""

def get_prompt():
    return PromptTemplate(
        template=PROMPT_TEMPLATE,
        input_variables=["context", "question"]
    )
