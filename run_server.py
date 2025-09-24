#!/usr/bin/env python3
"""
Script untuk menjalankan SLR Bot di production server
"""

import os
import sys
from app import app
from config import config

def main():
    """Main function untuk menjalankan server"""
    # Set environment
    env = os.environ.get('FLASK_ENV', 'production')
    config_class = config.get(env, config['default'])
    
    # Update app config
    app.config.from_object(config_class)
    
    print(f"Starting SLR Bot in {env} mode...")
    print(f"Server will run on {config_class.HOST}:{config_class.PORT}")
    
    # Create necessary directories
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs('results', exist_ok=True)
    
    # Run the application
    app.run(
        host=config_class.HOST,
        port=config_class.PORT,
        debug=config_class.DEBUG
    )

if __name__ == '__main__':
    main()
