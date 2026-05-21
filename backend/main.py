import os
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from google import genai

# Load .env variables
load_dotenv()

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Home route
@app.get("/")
def home():
    return {"message": "Backend is running successfully 🚀"}

# Request model
class Webpage(BaseModel):
    content: str


@app.post("/summarize")
def summarize(data: Webpage):

    try:
        # Gemini client
        client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

        # Clean + limit text
        text = " ".join(data.content.split())[:8000]

        # Prompt
        prompt = f"""
        You are an expert AI summarizer.

        Return output in this format:

        TL;DR:
        - one line summary

        Key Points:
        - bullet 1
        - bullet 2
        - bullet 3

        Important Insights:
        - insight 1
        - insight 2

        Rules:
        - Keep it concise
        - No long paragraphs
        - Ignore ads and navigation text

        TEXT:
        {text}
        """

        # Generate summary
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return {
            "summary": response.text
        }

    except Exception as e:
        return {
            "summary": f"Error: {str(e)}"
        }