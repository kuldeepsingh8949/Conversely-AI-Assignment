import pandas as pd
import os
from scraper import scrape_reviews
from processor import clean_text
from llm import summarize_review

def run(url):
    data = scrape_reviews(url)

    if not data:
        print("No reviews found. Using fallback sample data.")
        data = [
            {"review": "This product is very good and quality is amazing"},
            {"review": "Bad quality, not worth the price"},
            {"review": "Average product, okay for daily use"},
            {"review": "Excellent design and comfortable"},
            {"review": "Worst product I have ever bought"}
        ]

    results = []

    for item in data:
        cleaned = clean_text(item["review"])
        summary = summarize_review(cleaned)

        results.append({
            "original_review": item["review"],
            "cleaned_review": cleaned,
            "summary": summary
        })

    os.makedirs("output", exist_ok=True)

    df = pd.DataFrame(results)
    df.to_csv("output/reviews.csv", index=False)

    print("Saved to output/reviews.csv")


if __name__ == "__main__":
    url = input("Enter product URL: ")
    run(url)