from fastapi import FastAPI
from pydantic import BaseModel

import os
from dotenv import load_dotenv

import google.generativeai as genai


# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Create Gemini model
model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

# Create FastAPI app
app = FastAPI()


# Blueprint for incoming request
class QuestionData(BaseModel):
    topic: str


# Home route
@app.get("/")
def home():
    return {
        "message": "Welcome to Gemini API"
    }
@app.post("/ask")
def ask_question(user_question: QuestionData):

    response = model.generate_content(
        user_question.topic
    )

    return {
        "answer": response.text
    }