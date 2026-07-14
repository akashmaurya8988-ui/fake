# backend/app.py
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from scraper import extract_text_from_url
from nlp_engine import calculate_credibility
import os

app = Flask(__name__, static_folder='../frontend')
CORS(app) # Allows frontend to communicate with backend

# Route to serve the main HTML interface
@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

# Route to serve CSS and other static files
@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory(app.static_folder, path)

# The core Fake News Analysis API Endpoint
@app.route('/api/analyze', methods=['POST'])
def analyze_article():
    data = request.json
    input_type = data.get('type') # 'url' or 'text'
    content = data.get('content')
    
    if not content:
        return jsonify({"error": "No content provided"}), 400
        
    text_to_analyze = ""
    url_source = ""
    
    if input_type == 'url':
        url_source = content
        text_to_analyze, error = extract_text_from_url(content)
        if error:
            return jsonify({"error": error}), 400
    else:
        text_to_analyze = content

    # Pass the text to our AI/NLP engine
    report = calculate_credibility(text_to_analyze, url_source)
    
    # Return the structured JSON response
    return jsonify({
        "success": True,
        "report": report,
        "extracted_text_snippet": text_to_analyze[:200] + "..." # Send a snippet back
    })

if __name__ == '__main__':
    print("Starting VeriNews Backend on http://localhost:5000")
    app.run(debug=True, port=5000)