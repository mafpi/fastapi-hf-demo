# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

# Load a pre-trained Hugging Face model
model = pipeline("text-generation", model="gpt2")

app = FastAPI()

# Define the request body using Pydantic
class TextRequest(BaseModel):
    prompt: str

# Define the prediction endpoint
@app.post("/generate")
def generate_text(request: TextRequest):
    result = model(request.prompt, max_length=50)
    return {"generated_text": result[0]["generated_text"]}

# Health check endpoint
@app.get("/")
def read_root():
    return {"status": "ok", "model": "gpt2"}