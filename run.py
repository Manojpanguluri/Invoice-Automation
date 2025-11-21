#!/usr/bin/env python3
"""
Run script for the Invoice Processor application
"""

import sys
import os

# Add the project root to the path
sys.path.insert(0, os.path.dirname(__file__))

def main():
    try:
        # Import and run the main application
        from invoice_processor import main
        main()
    except ImportError as e:
        print(f"Error importing required modules: {e}")
        print("Please make sure all dependencies are installed:")
        print("pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"Error running the application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()