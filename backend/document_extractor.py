"""
Document Extractor Module
Extracts trust and trustee information from Form A documents.
"""

import logging
from docx import Document
from typing import Dict, Optional

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DocumentExtractor:
    """
    Extracts structured data from Form A documents.
    
    This class parses .docx files and extracts trust name, trustee details,
    and contact information from tables within the document.
    """
    
    def __init__(self, file_path: str):
        """
        Initialize the DocumentExtractor with a file path.
        
        Args:
            file_path: Path to the Form A .docx file
        """
        self.file_path = file_path
        try:
            self.document = Document(file_path)
            logger.info(f"Successfully loaded document: {file_path}")
        except Exception as e:
            logger.error(f"Failed to load document: {e}")
            raise
    
    def extract_data(self) -> Dict[str, Optional[str]]:
        """
        Extract all required data from the Form A document.
        
        Returns:
            Dictionary containing extracted fields:
            - trust_name
            - trustee_company
            - trustee_address
            - contact_person
            - phone_number
            - email
        """
        logger.info("Starting data extraction...")
        
        # Initialize result dictionary with None values
        extracted_data = {
            "trust_name": None,
            "trustee_company": None,
            "trustee_address": None,
            "contact_person": None,
            "phone_number": None,
            "email": None
        }
        
        # Field mappings for flexible matching
        field_mappings = {
            "trust_name": [
                "Name of Applicant",
                "Name of the Trust",
                "Name of Trust",
                "Trust Name"
            ],
            "trustee_company": [
                "Name of the Trustee Company",
                "Trustee Company",
                "Name of Trustee"
            ],
            "trustee_address": [
                "Registered Office Address",
                "Office Address",
                "Address"
            ],
            "contact_person": [
                "Name of Contact Person",
                "Contact Person",
                "Contact Name"
            ],
            "phone_number": [
                "Mobile number",
                "Mobile Number",
                "Direct Line Number",
                "Phone Number",
                "Contact Number",
                "Phone"
            ],
            "email": [
                "Email",
                "Email ID",
                "Email Address",
                "E-mail"
            ]
        }
        
        # Iterate through all tables in the document
        for table_idx, table in enumerate(self.document.tables):
            logger.debug(f"Processing table {table_idx + 1}/{len(self.document.tables)}")
            
            # Check each field mapping
            for field_key, field_labels in field_mappings.items():
                if extracted_data[field_key] is None:  # Only search if not found yet
                    for label in field_labels:
                        value = self._find_in_table(table, label)
                        if value:
                            extracted_data[field_key] = value
                            logger.info(f"Found {field_key}: {value[:50]}...")
                            break
        
        # Log extraction results
        found_count = sum(1 for v in extracted_data.values() if v is not None)
        logger.info(f"Extraction complete: {found_count}/6 fields found")
        
        return extracted_data
    
    def _find_in_table(self, table, label: str) -> Optional[str]:
        """
        Search for a label in a table and return the corresponding value.
        
        Args:
            table: python-docx Table object
            label: Label text to search for
        
        Returns:
            Extracted value if found, None otherwise
        """
        try:
            for row in table.rows:
                cells = row.cells
                
                # Check if there are at least 2 cells (label and value)
                if len(cells) < 2:
                    continue
                
                # Iterate through cells to find label
                for i in range(len(cells) - 1):
                    cell_text = self._clean_text(cells[i].text)
                    
                    # Case-insensitive matching
                    if label.lower() in cell_text.lower():
                        # Get value from next cell
                        value = self._clean_text(cells[i + 1].text)
                        
                        # Return value if not empty
                        if value and value.strip():
                            return value
                        
                        # Sometimes value might be in the same cell after a colon
                        if ':' in cell_text:
                            parts = cells[i].text.split(':', 1)
                            if len(parts) > 1:
                                value = self._clean_text(parts[1])
                                if value and value.strip():
                                    return value
        
        except Exception as e:
            logger.debug(f"Error searching table for '{label}': {e}")
        
        return None
    
    def _clean_text(self, text: str) -> str:
        """
        Clean extracted text by removing extra whitespace and special characters.
        
        Args:
            text: Raw text from document
        
        Returns:
            Cleaned text
        """
        if not text:
            return ""
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        # Strip leading/trailing whitespace
        text = text.strip()
        
        return text

