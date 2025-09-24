#!/usr/bin/env python3
"""
Script untuk test API bot SLR
"""

import requests
import json
import os

def test_homepage():
    """Test homepage endpoint"""
    print("🔍 Testing homepage...")
    try:
        response = requests.get('http://127.0.0.1:5000/')
        if response.status_code == 200:
            print("✅ Homepage: OK")
            print(f"   Content length: {len(response.text)} characters")
            return True
        else:
            print(f"❌ Homepage: Error {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Homepage: {e}")
        return False

def test_upload():
    """Test upload endpoint"""
    print("\n📁 Testing file upload...")
    try:
        # Test dengan file CSV
        with open('test_data.csv', 'rb') as f:
            files = {'files': ('test_data.csv', f, 'text/csv')}
            response = requests.post('http://127.0.0.1:5000/upload', files=files)
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Upload: OK")
            print(f"   Files uploaded: {len(data.get('files', []))}")
            return data.get('files', [])
        else:
            print(f"❌ Upload: Error {response.status_code}")
            print(f"   Response: {response.text}")
            return []
    except Exception as e:
        print(f"❌ Upload: {e}")
        return []

def test_extract(uploaded_files):
    """Test extraction endpoint"""
    print("\n⚙️ Testing data extraction...")
    try:
        data = {
            'research_question': 'What are the applications of machine learning in healthcare?',
            'keywords': ['machine learning', 'healthcare', 'diagnosis', 'prediction'],
            'inclusion_criteria': ['healthcare', 'medical'],
            'exclusion_criteria': ['marketing', 'advertisement'],
            'uploaded_files': uploaded_files
        }
        
        response = requests.post('http://127.0.0.1:5000/extract', 
                              json=data,
                              headers={'Content-Type': 'application/json'})
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Extraction: OK")
            print(f"   Total records: {result.get('total_records', 0)}")
            print(f"   Filtered records: {result.get('filtered_records', 0)}")
            print(f"   Preview count: {len(result.get('preview', []))}")
            return result.get('result_id')
        else:
            print(f"❌ Extraction: Error {response.status_code}")
            print(f"   Response: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Extraction: {e}")
        return None

def test_download(result_id):
    """Test download endpoint"""
    print("\n📥 Testing download...")
    try:
        response = requests.get(f'http://127.0.0.1:5000/download/{result_id}')
        if response.status_code == 200:
            print("✅ Download: OK")
            print(f"   File size: {len(response.content)} bytes")
            print(f"   Content type: {response.headers.get('content-type', 'unknown')}")
            return True
        else:
            print(f"❌ Download: Error {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Download: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Testing SLR Bot API")
    print("=" * 50)
    
    # Test homepage
    if not test_homepage():
        print("\n❌ Homepage test failed. Make sure server is running.")
        return
    
    # Test upload
    uploaded_files = test_upload()
    if not uploaded_files:
        print("\n❌ Upload test failed.")
        return
    
    # Test extraction
    result_id = test_extract(uploaded_files)
    if not result_id:
        print("\n❌ Extraction test failed.")
        return
    
    # Test download
    test_download(result_id)
    
    print("\n" + "=" * 50)
    print("🎉 All tests completed!")
    print(f"📊 Result ID: {result_id}")
    print("🌐 Open http://127.0.0.1:5000 in your browser to see the UI")

if __name__ == '__main__':
    main()
