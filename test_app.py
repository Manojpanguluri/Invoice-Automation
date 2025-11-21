import unittest
import os
import sys
import tempfile
import shutil
from unittest.mock import patch, MagicMock

# Add the project root to the path
sys.path.insert(0, os.path.dirname(__file__))


class TestInvoiceProcessorApp(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        # Create a temporary directory for testing
        self.test_dir = tempfile.mkdtemp()
        
        # Create a dummy PDF file for testing
        self.test_pdf = os.path.join(self.test_dir, "test_invoice.pdf")
        with open(self.test_pdf, "w") as f:
            f.write("%PDF-1.4 Test PDF Content")
    
    def tearDown(self):
        """Clean up after each test method."""
        # Remove the temporary directory
        shutil.rmtree(self.test_dir)
    
    def test_app_creation(self):
        """Test that the app can be imported and instantiated"""
        # This test mainly checks that imports work correctly
        try:
            import tkinter as tk
            from invoice_processor import InvoiceProcessor
            
            # Create a minimal Tk root for testing
            root = tk.Tk()
            root.withdraw()  # Hide the window
            
            # Create the app instance
            app = InvoiceProcessor(root)
            
            # Check that the app was created
            self.assertIsNotNone(app)
            
            # Destroy the root to clean up
            root.destroy()
            
        except ImportError as e:
            self.fail(f"Failed to import app modules: {e}")
        except Exception as e:
            self.fail(f"Failed to create app instance: {e}")
    
    def test_folder_browsing(self):
        """Test folder browsing functionality"""
        try:
            import tkinter as tk
            from invoice_processor import InvoiceProcessor
            
            # Create a minimal Tk root for testing
            root = tk.Tk()
            root.withdraw()  # Hide the window
            
            # Create the app instance
            app = InvoiceProcessor(root)
            
            # Set the folder path directly (simulating folder selection)
            app.invoices_folder.set(self.test_dir)
            
            # Populate the PDF list
            app.populate_pdf_list()
            
            # Check that our test PDF is in the list
            values = app.pdf_combo['values']
            self.assertIn("test_invoice.pdf", values)
            
            # Destroy the root to clean up
            root.destroy()
            
        except Exception as e:
            self.fail(f"Folder browsing test failed: {e}")


if __name__ == '__main__':
    unittest.main()