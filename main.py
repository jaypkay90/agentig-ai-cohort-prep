from fastapi import FastAPI
from pydantic import BaseModel
import anthropic
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY"),
)

@app.get("/") # endpointk
def home():
    return {
        "message": "My first FastAPI Backend"
    }

# Pydantic class
class Question(BaseModel):
    question: str

@app.post("/ask")
def ask(input_data: Question):
    response = client.messages.create(
        model=os.environ.get("ANTHROPIC_MODEL"),
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": input_data.question
            }
        ]
    )
    # print(response.model_dump_json(indent=2, exclude_none=True))

    answer = ""
    for block in response.content:
        if block.type == "text":
            answer += block.text
    
    return {"answer": answer}