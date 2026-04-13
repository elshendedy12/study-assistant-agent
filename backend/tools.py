from rag import SimpleRAG
from llm import llm

rag = SimpleRAG()

# ---------------- EXPLAIN ----------------
def explain_tool(topic):
    return llm(f"Explain this simply: {topic}")

# ---------------- QUIZ ----------------
def quiz_tool(topic):
    return llm(f"Generate a quiz about: {topic}")

# ---------------- EVALUATE ----------------
def evaluate_tool(answer):
    return llm(f"Evaluate this answer and give score + feedback: {answer}")

# ---------------- RAG TOOL (NEW) ----------------
def rag_tool(input_text):
    """
    Input format:
    If user uploaded file → already stored in vector DB
    Then user asks question → we retrieve answer
    """
    return rag.ask(input_text)