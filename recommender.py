import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class BookRecommender:
    def __init__(self, csv_path: str):
        self.df = pd.read_csv(csv_path).fillna("")

        # Combine useful text fields
        self.df["text"] = (
            self.df["Title"].fillna("") + " " +
            self.df["Authors"].fillna("") + " " +
            self.df["Description"].fillna("") + " " +
            self.df["Category"].fillna("")
        )

        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.book_vectors = self.vectorizer.fit_transform(self.df["text"])

    def recommend(self, query: str, top_k: int = 5):
        query_vector = self.vectorizer.transform([query])

        similarities = cosine_similarity(
            query_vector,
            self.book_vectors
        ).flatten()

        top_indices = similarities.argsort()[-top_k:][::-1]

        return self.df.iloc[top_indices][
            ["Title", "Authors", "Category", "Description"]
        ].to_dict(orient="records")
    

if __name__ == "__main__":
    books_path = "books_data/BooksDatasetClean.csv"
    recommender = BookRecommender(books_path)

    query = "books about habits and productivity"

    results = recommender.recommend(query)

    print(f"\nRecommendations for: {query}\n")
    print(results)