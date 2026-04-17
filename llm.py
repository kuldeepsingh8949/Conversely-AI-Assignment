def summarize_review(text):
    text = text.lower()

    if any(word in text for word in ["good", "excellent", "amazing", "recommended"]):
        return "Positive"
    elif any(word in text for word in ["bad", "poor", "worst", "disappointed"]):
        return "Negative"
    else:
        return "Neutral"