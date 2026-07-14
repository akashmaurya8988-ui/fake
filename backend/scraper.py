# backend/scraper.py
import requests
from bs4 import BeautifulSoup

def extract_text_from_url(url):
    """Fetches and extracts the main text body from a given news URL."""
    try:
        # Headers to simulate a real browser request
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code != 200:
            return None, f"Error: Unable to access URL (Status Code: {response.status_code})"
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Extract text from paragraph tags (most common for news articles)
        paragraphs = soup.find_all('p')
        article_text = ' '.join([p.get_text() for p in paragraphs])
        
        # Clean up whitespace
        clean_text = ' '.join(article_text.split())
        
        if len(clean_text) < 50:
            return None, "Error: Not enough text found to analyze."
            
        return clean_text, None
        
    except Exception as e:
        return None, f"Error scraping URL: {str(e)}"