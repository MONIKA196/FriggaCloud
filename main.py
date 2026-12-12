
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get Google API key
API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY) if API_KEY else None

# Create FastAPI app
app = FastAPI(title="My AI Chatbot")

# Define request structure
class ChatRequest(BaseModel):
    question: str

# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to My AI Chatbot",
        "status": "Running"
    }

# AI Chat endpoint


@app.post("/chat")
def chat(request: ChatRequest):

    if client is None:
        raise HTTPException(
            status_code=500,
            detail="Gemini API key is missing"
        )

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:
        response = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=request.question
        )

        return {
            "question": request.question,
            "answer": response.output_text
        }

    except Exception as e:
        print("GEMINI ERROR:", repr(e))

        raise HTTPException(
            status_code=502,
            detail="Gemini API request failed. Check the VS Code terminal."
        )
