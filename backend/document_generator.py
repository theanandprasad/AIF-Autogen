"""
Document Generator Module
Generates Annex A documents from templates with data replacement.
"""

import logging
import os
from datetime import datetime
from docx import Document
from typing import Dict

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DocumentGenerator:
    """
    Generates Annex A documents by replacing placeholders in a template.
    
    This class loads a template document, replaces placeholder text with
    actual data, and saves the generated document while preserving formatting.
    """
    
    def __init__(self, template_path: str, output_dir: str):
        """
        Initialize the DocumentGenerator.
        
        Args:
            template_path: Path to the Annex A template .docx file
            output_dir: Directory where generated documents will be saved
        """
        self.template_path = template_path
        self.output_dir = output_dir
        
        # Create output directory if it doesn't exist
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            logger.info(f"Created output directory: {output_dir}")
        
        # Verify template exists
        if not os.path.exists(template_path):
            raise FileNotFoundError(f"Template not found: {template_path}")
        
        logger.info(f"DocumentGenerator initialized with template: {template_path}")
    
    def generate(self, data: Dict[str, str]) -> str:
        """
        Generate an Annex A document with the provided data.
        
        Args:
            data: Dictionary containing:
                - trust_name: Name of the trust
                - place: Place of signing
                - date: Date of undertaking
                - signatory_name: Name of authorized signatory
                - designation: Designation of signatory
                - contact_no: Contact number
                - email_id: Email address
        
        Returns:
            Full path to the generated document
        """
        logger.info("Starting document generation...")
        
        # Validate required fields
        required_fields = [
            'trust_name', 'place', 'date', 'signatory_name',
            'designation', 'contact_no', 'email_id'
        ]
        
        for field in required_fields:
            if field not in data or not data[field]:
                raise ValueError(f"Missing required field: {field}")
        
        # Load template
        try:
            doc = Document(self.template_path)
            logger.info("Template loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load template: {e}")
            raise
        
        # Define placeholder mappings
        replacements = {
            "[Trust Name]": data['trust_name'],
            "[Place]": data['place'],
            "[Date]": data['date'],
            "[Name]": data['signatory_name'],
            "[Designation]": data['designation'],
            "[Contact No]": data['contact_no'],
            "[Email ID]": data['email_id'],
            # Additional common placeholder formats
            "Place: []": f"Place: {data['place']}",
            "Date: []": f"Date: {data['date']}",
            "Name: []": f"Name: {data['signatory_name']}",
            "Designation: []": f"Designation: {data['designation']}",
            "Contact No: []": f"Contact No: {data['contact_no']}",
            "Email ID: []": f"Email ID: {data['email_id']}",
        }
        
        # Replace placeholders in paragraphs
        for paragraph in doc.paragraphs:
            self._replace_text_in_paragraph(paragraph, replacements)
        
        # Replace placeholders in tables
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for paragraph in cell.paragraphs:
                        self._replace_text_in_paragraph(paragraph, replacements)
        
        # Generate output filename with timestamp
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_filename = f"Annex_A_{timestamp}.docx"
        output_path = os.path.join(self.output_dir, output_filename)
        
        # Save generated document
        try:
            doc.save(output_path)
            logger.info(f"Document generated successfully: {output_path}")
            return output_path
        except Exception as e:
            logger.error(f"Failed to save document: {e}")
            raise
    
    def _replace_text_in_paragraph(self, paragraph, replacements: Dict[str, str]):
        """
        Replace text in a paragraph while preserving formatting.
        
        This method uses run-level replacement to maintain character formatting
        (bold, italic, font, size, etc.).
        
        Args:
            paragraph: python-docx Paragraph object
            replacements: Dictionary of {old_text: new_text} mappings
        """
        # Get full paragraph text
        full_text = paragraph.text
        
        # Check if any replacement is needed
        needs_replacement = False
        for old_text in replacements.keys():
            if old_text in full_text:
                needs_replacement = True
                break
        
        if not needs_replacement:
            return
        
        # Perform all replacements on the full text
        new_text = full_text
        for old_text, replacement in replacements.items():
            new_text = new_text.replace(old_text, replacement)
        
        # If text changed, update the paragraph
        if new_text != full_text:
            # Simple approach: replace all text in first run, clear others
            # This preserves paragraph formatting but uses first run's character formatting
            if paragraph.runs:
                paragraph.runs[0].text = new_text
                # Clear remaining runs
                for i in range(len(paragraph.runs) - 1, 0, -1):
                    paragraph.runs[i].text = ""

