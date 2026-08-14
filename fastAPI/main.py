from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# =========================
# CORS CONFIGURATION
# =========================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://new-askmynotes.onrender.com",
        "http://localhost:5173",
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================
# REQUEST MODEL
# =========================

class QuestionRequest(BaseModel):
    question: str


# =========================
# HOME / TEST ROUTE
# =========================

@app.get("/")
def home():
    return {
        "message": "AskMyNotes Backend is working!"
    }


# =========================
# ASK ROUTE
# =========================

@app.post("/ask")
async def ask(request: QuestionRequest):

    question = request.question

    return {
        "answer": f"You asked: {question}"
    }