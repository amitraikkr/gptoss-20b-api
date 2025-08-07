from fastapi import FastAPI, Request
from pydantic import BaseModel
from transformers import pipeline

app = FastAPI()

# Load the model (on CPU)
generator = pipeline(
    "text-generation",
    model="openai/gpt-oss-20b",
    device=-1  # run on CPU
)

class PromptRequest(BaseModel):
    prompt: str
    max_new_tokens: int = 64

@app.post("/generate")
def generate_text(request: PromptRequest):
    output = generator(request.prompt, max_new_tokens=request.max_new_tokens)
    return {"response": output[0]["generated_text"]}