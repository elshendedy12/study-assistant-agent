from llm import llm
from tools import explain_tool, quiz_tool, evaluate_tool, rag_tool

TOOLS = {
    "explain": explain_tool,
    "quiz": quiz_tool,
    "evaluate": evaluate_tool,
    "rag": rag_tool
}

def agent(user_input):
    prompt = f"""
You are an AI Study Agent with tools:

TOOLS:
- explain(topic)
- quiz(topic)
- evaluate(answer)
- rag(question about uploaded documents)

Decide the correct tool.

IMPORTANT:
If user mentions:
- file, pdf, document, upload → use rag

User input: {user_input}

Return ONLY:
tool: <tool>
input: <input>
"""

    response = llm(prompt)

    try:
        lines = response.strip().split("\n")
        tool = lines[0].replace("tool:", "").strip()
        tool_input = lines[1].replace("input:", "").strip()

        if tool in TOOLS:
            return TOOLS[tool](tool_input)

        return "Tool not found"

    except:
        return "Agent parsing error"