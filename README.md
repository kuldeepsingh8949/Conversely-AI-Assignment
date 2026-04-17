# LLM Review Analyzer

## Overview
This project scrapes product reviews from an e-commerce page and uses an LLM API to generate summaries or sentiment analysis.

## Features
- Web scraping using BeautifulSoup
- Text preprocessing
- LLM integration (OpenAI API)
- Structured output (CSV)

## How to Run
1. Install dependencies:
   pip install -r requirements.txt

2. Add API key in .env file

3. Run:
   python main.py

## Product URL Used
(Example: Flipkart product page)

## Design Choices
- Modular architecture (scraper, processor, llm)
- Error handling for API failures
- Clean and readable code

## Limitations
- Some websites block scraping
- API rate limits may slow processing