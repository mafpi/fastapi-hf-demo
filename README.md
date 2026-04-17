# Book Recommender API

A simple book recommendation project built with FastAPI and scikit-learn.
It takes a natural-language prompt (for example, "books about habits and productivity") and returns the most relevant books using TF-IDF + cosine similarity.

## Features

- FastAPI backend with a clean `POST /recommend` endpoint
- Content-based recommendation engine using TF-IDF vectors
- Simple HTML frontend for trying recommendations quickly
- CORS configured for local frontend development
- Docker support for containerized runs

## Project Structure

```
.
|-- main.py             # FastAPI app and endpoints
|-- recommender.py      # Recommendation logic
|-- index.html          # Simple frontend UI
|-- Dockerfile          # Container setup
|-- requirements.txt    # Python dependencies
|-- books_data/         # Data files used by recommender
```

## How It Works

1. The backend initializes a `BookRecommender` at startup.
2. The recommender combines text fields into one searchable text per book.
3. A TF-IDF vectorizer transforms book text and user query into vectors.
4. Cosine similarity ranks the closest matches.
5. Top recommendations are returned as JSON.

## API


### Recommend Books

- Method: `POST`
- Path: `/recommend`
- Request body:

```json
{
	"prompt": "books about habits and productivity"
}
```

- Response shape:

```json
{
	"query": "books about habits and productivity",
	"recommendations": [
		{
			"Title": "...",
			"Authors": "...",
			"Category": "...",
			"Description": "..."
		}
	]
}
```

## Local Setup

### 1. Create and activate a virtual environment

Windows (cmd):

```bat
py -m venv venv
venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the API

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Server URL:

- API root: `http://localhost:8000/`
- Interactive docs (Swagger): `http://localhost:8000/docs`

## Frontend Usage

Open `index.html` in your browser, type a prompt, and click **Recommend Books**.

The frontend sends requests to:

`http://localhost:8000/recommend`

## Run with Docker

### Build image

```bash
docker build -t book-recommender .
```

### Run container

```bash
docker run --rm -p 8000:8000 book-recommender
```

Then open:

- `http://localhost:8000/`
- `http://localhost:8000/docs`

## Tech Stack

- Python
- FastAPI
- Uvicorn
- pandas
- scikit-learn
- HTML + JavaScript (vanilla)

## Notes

- CORS currently allows local frontend origins (`localhost:5500` and `127.0.0.1:5500`).
- If you change the frontend host/port, update CORS settings in `main.py`.
