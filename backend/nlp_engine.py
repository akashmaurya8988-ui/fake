# backend/nlp_engine.py
from textblob import TextBlob
import urllib.parse

# Mock database of trusted domains (Exp 3: SOURCE_DOMAIN table)
TRUSTED_DOMAINS = ['bbc.com', 'reuters.com', 'apnews.com', 'npr.org']
# Mock database of known fake/satire domains
FAKE_DOMAINS = ['theonion.com', 'infowars.com']

def calculate_credibility(text, url=""):
    """Analyzes text subjectivity and domain trust to generate a score (0-100)."""
    
    # 1. NLP Linguistic Analysis
    blob = TextBlob(text)
    # Subjectivity ranges from 0.0 (objective) to 1.0 (subjective)
    subjectivity = blob.sentiment.subjectivity
    
    # Base score: Highly objective text scores higher.
    nlp_score = int(100 - (subjectivity * 100))
    
    # 2. Source Domain Analysis
    domain_modifier = 0
    if url:
        parsed_url = urllib.parse.urlparse(url).netloc.lower()
        
        # Check if trusted domain is in the URL (e.g., www.bbc.com)
        if any(trusted in parsed_url for trusted in TRUSTED_DOMAINS):
            domain_modifier = 20  # Boost for trusted sources
        elif any(fake in parsed_url for fake in FAKE_DOMAINS):
            domain_modifier = -40 # Penalty for known fake sources
            
    # 3. Final Calculation (Exp 9: Credibility Calculator Logic)
    final_score = nlp_score + domain_modifier
    
    # Cap the score between 0 and 100
    final_score = max(0, min(final_score, 100))
    
    # Determine Risk Category
    if final_score >= 70:
        risk_category = "Verified / Safe"
    elif final_score >= 40:
        risk_category = "Suspect / Caution"
    else:
        risk_category = "High Risk / Fake News"
        
    return {
        "score": final_score,
        "risk_category": risk_category,
        "subjectivity_index": round(subjectivity, 2)
    }