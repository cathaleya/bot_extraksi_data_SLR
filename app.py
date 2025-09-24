from flask import Flask, render_template, request, jsonify, send_file, redirect, url_for, flash
from flask_cors import CORS
import pandas as pd
import os
import json
import uuid
from werkzeug.utils import secure_filename
import PyPDF2
import rispy
from datetime import datetime
import re
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 200 * 1024 * 1024  # 200MB max file size
CORS(app)

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('results', exist_ok=True)

ALLOWED_EXTENSIONS = {'csv', 'txt', 'ris', 'pdf'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_pdf(file_path):
    """Extract text from PDF file"""
    try:
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
        return text
    except Exception as e:
        print(f"Error extracting PDF: {e}")
        return ""

def parse_ris_file(file_path):
    """Parse RIS file and return structured data"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            entries = rispy.load(file)
        return entries
    except Exception as e:
        print(f"Error parsing RIS file: {e}")
        return []

def parse_csv_file(file_path):
    """Parse CSV file and return DataFrame"""
    try:
        df = pd.read_csv(file_path)
        return df
    except Exception as e:
        print(f"Error parsing CSV file: {e}")
        return pd.DataFrame()

def parse_txt_file(file_path):
    """Parse TXT file and return text content"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        return content
    except Exception as e:
        print(f"Error parsing TXT file: {e}")
        return ""

def apply_prisma_filters(data, keywords, research_question, inclusion_criteria, exclusion_criteria):
    """Apply PRISMA 2020 filtering criteria"""
    filtered_data = []
    
    for item in data:
        # Extract text content for analysis
        text_content = ""
        if isinstance(item, dict):
            # For RIS entries
            text_content = " ".join([str(v) for v in item.values() if v])
        elif isinstance(item, str):
            text_content = item
        elif hasattr(item, 'to_dict'):
            # For DataFrame rows
            text_content = " ".join([str(v) for v in item.to_dict().values() if v])
        
        # Convert to lowercase for case-insensitive matching
        text_lower = text_content.lower()
        keywords_lower = [kw.lower() for kw in keywords]
        
        # Check inclusion criteria
        inclusion_score = 0
        for keyword in keywords_lower:
            if keyword in text_lower:
                inclusion_score += 1
        
        # Check exclusion criteria
        exclusion_found = False
        for exclusion in exclusion_criteria:
            if exclusion.lower() in text_lower:
                exclusion_found = True
                break
        
        # Apply PRISMA filtering logic
        if inclusion_score > 0 and not exclusion_found:
            item['inclusion_score'] = inclusion_score
            item['research_relevance'] = calculate_relevance(text_content, research_question)
            filtered_data.append(item)
    
    # Sort by relevance and inclusion score
    filtered_data.sort(key=lambda x: (x.get('research_relevance', 0), x.get('inclusion_score', 0)), reverse=True)
    
    return filtered_data

def calculate_relevance(text, research_question):
    """Calculate relevance score using TF-IDF and cosine similarity"""
    try:
        # Simple keyword matching for now
        question_words = set(word_tokenize(research_question.lower()))
        text_words = set(word_tokenize(text.lower()))
        
        # Remove stopwords
        stop_words = set(stopwords.words('english'))
        question_words = question_words - stop_words
        text_words = text_words - stop_words
        
        # Calculate Jaccard similarity
        intersection = len(question_words.intersection(text_words))
        union = len(question_words.union(text_words))
        
        if union == 0:
            return 0
        
        return intersection / union
    except Exception as e:
        print(f"Error calculating relevance: {e}")
        return 0

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_files():
    if 'files' not in request.files:
        return jsonify({'error': 'No files uploaded'}), 400
    
    files = request.files.getlist('files')
    uploaded_files = []
    
    for file in files:
        if file and file.filename and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            unique_filename = f"{uuid.uuid4()}_{filename}"
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
            file.save(file_path)
            uploaded_files.append({
                'original_name': filename,
                'saved_name': unique_filename,
                'path': file_path,
                'size': os.path.getsize(file_path)
            })
    
    return jsonify({
        'message': f'Successfully uploaded {len(uploaded_files)} files',
        'files': uploaded_files
    })

@app.route('/extract', methods=['POST'])
def extract_data():
    try:
        data = request.get_json()
        keywords = data.get('keywords', [])
        research_question = data.get('research_question', '')
        inclusion_criteria = data.get('inclusion_criteria', [])
        exclusion_criteria = data.get('exclusion_criteria', [])
        uploaded_files = data.get('uploaded_files', [])
        
        all_data = []
        
        # Process each uploaded file
        for file_info in uploaded_files:
            file_path = file_info['path']
            file_extension = file_info['original_name'].rsplit('.', 1)[1].lower()
            
            if file_extension == 'pdf':
                text = extract_text_from_pdf(file_path)
                if text:
                    all_data.append({
                        'title': file_info['original_name'],
                        'content': text,
                        'file_type': 'pdf',
                        'file_name': file_info['original_name']
                    })
            
            elif file_extension == 'ris':
                entries = parse_ris_file(file_path)
                for entry in entries:
                    entry['file_type'] = 'ris'
                    entry['file_name'] = file_info['original_name']
                    all_data.append(entry)
            
            elif file_extension == 'csv':
                df = parse_csv_file(file_path)
                for _, row in df.iterrows():
                    row_dict = row.to_dict()
                    row_dict['file_type'] = 'csv'
                    row_dict['file_name'] = file_info['original_name']
                    all_data.append(row_dict)
            
            elif file_extension == 'txt':
                content = parse_txt_file(file_path)
                if content:
                    all_data.append({
                        'title': file_info['original_name'],
                        'content': content,
                        'file_type': 'txt',
                        'file_name': file_info['original_name']
                    })
        
        # Apply PRISMA filtering
        filtered_data = apply_prisma_filters(all_data, keywords, research_question, inclusion_criteria, exclusion_criteria)
        
        # Save results
        result_id = str(uuid.uuid4())
        result_file = f'results/{result_id}.json'
        
        with open(result_file, 'w', encoding='utf-8') as f:
            json.dump({
                'metadata': {
                    'timestamp': datetime.now().isoformat(),
                    'total_records': len(all_data),
                    'filtered_records': len(filtered_data),
                    'keywords': keywords,
                    'research_question': research_question,
                    'inclusion_criteria': inclusion_criteria,
                    'exclusion_criteria': exclusion_criteria
                },
                'data': filtered_data
            }, f, ensure_ascii=False, indent=2)
        
        return jsonify({
            'success': True,
            'result_id': result_id,
            'total_records': len(all_data),
            'filtered_records': len(filtered_data),
            'preview': filtered_data[:10]  # Show first 10 results as preview
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download/<result_id>')
def download_results(result_id):
    try:
        result_file = f'results/{result_id}.json'
        
        if not os.path.exists(result_file):
            return jsonify({'error': 'Result not found'}), 404
        
        with open(result_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Convert to DataFrame for CSV export
        df = pd.DataFrame(data['data'])
        
        # Create CSV file
        csv_filename = f'SLR_Results_{result_id}.csv'
        csv_path = f'results/{csv_filename}'
        df.to_csv(csv_path, index=False, encoding='utf-8')
        
        return send_file(csv_path, as_attachment=True, download_name=csv_filename)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/preview/<result_id>')
def preview_results(result_id):
    try:
        result_file = f'results/{result_id}.json'
        
        if not os.path.exists(result_file):
            return jsonify({'error': 'Result not found'}), 404
        
        with open(result_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        return jsonify(data)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
