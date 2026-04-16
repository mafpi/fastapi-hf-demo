# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from recommender import BookRecommender
from fastapi.middleware.cors import CORSMiddleware


# Load the book recommender
recommender = BookRecommender("books_data/BooksDatasetClean.csv")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define the request body using Pydantic
class TextRequest(BaseModel):
    prompt: str

# Define the prediction endpoint
@app.post("/recommend")
def recommend_books(request: TextRequest):
    result = recommender.recommend(request.prompt)
    return {
        "query": request.prompt, 
        "recommendations": result
        }

# Health check endpoint
@app.get("/")
def read_root():
    return {"status": "ok"}