from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import os

from agent import agent
from rag import SimpleRAG

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

rag = SimpleRAG()

# ---------------- CHAT ----------------
@app.post("/chat")
def chat(user_input: str):
    return {"response": agent(user_input)}

# ---------------- UPLOAD FILE ----------------
@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    try:
        os.makedirs("rag_store", exist_ok=True)

        path = f"rag_store/{file.filename}"
        with open(path, "wb") as f:
            f.write(await file.read())

        result = rag.add_pdf(path)

        return {"message": result}

    except Exception as e:
        return {"error": str(e)}