from fastapi import APIRouter
from app.schemas.ai import PromptInput, PromptOutput
from openai import OpenAI
from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv() 
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_BASE_URL=os.getenv("OPENROUTER_BASE_URL")
OPENROUTER_MODEL=os.getenv("OPENROUTER_MODEL")

router = APIRouter(prefix="/ai", tags=["ai"])

@router.post("/")
def get_answer(prompt: PromptInput):
    client = OpenAI(
      base_url=f"{OPENROUTER_BASE_URL}",

    api_key=f"{OPENROUTER_API_KEY}",
    )

    completion = client.chat.completions.create(
        extra_headers={
        },
        model=f"{OPENROUTER_MODEL}",
        messages=[
            {
            "role": "user",
            "content": prompt.prompt
            }
        ]
    )    
    
    response = PromptOutput(
        response=completion.choices[0].message.content.encode("utf-8")
    )
    return response

