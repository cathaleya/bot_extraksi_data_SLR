#!/usr/bin/env python3
"""
Script untuk download NLTK data yang diperlukan
"""

import nltk

def download_nltk_data():
    """Download required NLTK data"""
    print("Downloading NLTK data...")
    
    try:
        nltk.download('punkt')
        print("✅ punkt downloaded")
    except Exception as e:
        print(f"❌ punkt error: {e}")
    
    try:
        nltk.download('punkt_tab')
        print("✅ punkt_tab downloaded")
    except Exception as e:
        print(f"❌ punkt_tab error: {e}")
    
    try:
        nltk.download('stopwords')
        print("✅ stopwords downloaded")
    except Exception as e:
        print(f"❌ stopwords error: {e}")
    
    print("NLTK data setup completed!")

if __name__ == '__main__':
    download_nltk_data()
