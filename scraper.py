def scrape_reviews(url):
    # Static sample reviews (realistic)
    reviews = [
        {"review": "This product is really good and the quality is amazing"},
        {"review": "I am not satisfied, the material feels cheap"},
        {"review": "Average product, worth the price"},
        {"review": "Excellent design and very comfortable to wear"},
        {"review": "Worst purchase, totally disappointed"},
        {"review": "Good value for money"},
        {"review": "Fabric quality is poor"},
        {"review": "Amazing product, highly recommended"},
        {"review": "Not worth buying"},
        {"review": "Decent product for daily use"}
    ]

    print("Scraped reviews:", len(reviews))
    return reviews