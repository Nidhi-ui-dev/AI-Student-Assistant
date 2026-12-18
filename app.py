
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

app = FastAPI()

class Question(BaseModel):
    question: str

@app.post("/ask")
def ask_ai(data: Question):

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=data.question
    )

    return {"answer": response.text}