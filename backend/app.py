"""
Flask Application for Annex A Generator
Main web application that handles file uploads, data extraction, and document generation.
"""

import os
import logging
from datetime import datetime
from flask import Flask, request, render_template, send_file, jsonify
from werkzeug.utils import secure_filename
from document_extractor import DocumentExtractor
from document_generator import DocumentGenerator

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__, 
            template_folder='../templates',
            static_folder='../static')

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'uploads')
app.config['OUTPUT_FOLDER'] = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'outputs')
app.config['TEMPLATE_PATH'] = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'docs', 'Annex A - Trustee Undertaking - Form A.docx')
ALLOWED_EXTENSIONS = {'docx'}

# Create directories if they don't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

logger.info("Flask application initialized")
logger.info(f"Upload folder: {app.config['UPLOAD_FOLDER']}")
logger.info(f"Output folder: {app.config['OUTPUT_FOLDER']}")
logger.info(f"Template path: {app.config['TEMPLATE_PATH']}")


def allowed_file(filename):
    """
    Check if file has an allowed extension.
    
    Args:
        filename: Name of the file to check
    
    Returns:
        True if file extension is allowed, False otherwise
    """
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def index():
    """
    Render the main application page.
    
    Returns:
        Rendered HTML template
    """
    logger.info("Index page accessed")
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_file():
    """
    Handle Form A file upload and extract data.
    
    Returns:
        JSON response with extracted data or error message
    """
    logger.info("Upload endpoint called")
    
    try:
        # Check if file is present in request
        if 'form_a_file' not in request.files:
            logger.warning("No file part in request")
            return jsonify({
                'status': 'error',
                'message': 'No file uploaded. Please select a file.'
            }), 400
        
        file = request.files['form_a_file']
        
        # Check if file is selected
        if file.filename == '':
            logger.warning("Empty filename")
            return jsonify({
                'status': 'error',
                'message': 'No file selected. Please choose a file.'
            }), 400
        
        # Check if file type is allowed
        if not allowed_file(file.filename):
            logger.warning(f"Invalid file type: {file.filename}")
            return jsonify({
                'status': 'error',
                'message': 'Invalid file format. Please upload a .docx file.'
            }), 400
        
        # Save file with timestamp to avoid conflicts
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        original_filename = secure_filename(file.filename)
        filename = f"{timestamp}_{original_filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        file.save(filepath)
        logger.info(f"File saved: {filepath}")
        
        # Extract data from document
        try:
            extractor = DocumentExtractor(filepath)
            extracted_data = extractor.extract_data()
            logger.info("Data extraction successful")
            
            # Return extracted data
            return jsonify({
                'status': 'success',
                'data': extracted_data
            }), 200
        
        except Exception as e:
            logger.error(f"Extraction error: {str(e)}")
            return jsonify({
                'status': 'error',
                'message': f'Failed to extract data from document: {str(e)}'
            }), 500
    
    except Exception as e:
        logger.error(f"Upload error: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': f'Upload failed: {str(e)}'
        }), 500


@app.route('/generate', methods=['POST'])
def generate_document():
    """
    Generate Annex A document with provided data.
    
    Returns:
        JSON response with download URL or error message
    """
    logger.info("Generate endpoint called")
    
    try:
        # Get JSON data from request
        data = request.get_json()
        
        if not data:
            logger.warning("No data provided")
            return jsonify({
                'status': 'error',
                'message': 'No data provided.'
            }), 400
        
        # Validate required fields
        required_fields = [
            'trust_name', 'place', 'date', 'signatory_name',
            'designation', 'contact_no', 'email_id'
        ]
        
        missing_fields = [field for field in required_fields if field not in data or not data[field]]
        
        if missing_fields:
            logger.warning(f"Missing fields: {missing_fields}")
            return jsonify({
                'status': 'error',
                'message': f'Missing required fields: {", ".join(missing_fields)}'
            }), 400
        
        # Generate document
        try:
            generator = DocumentGenerator(
                app.config['TEMPLATE_PATH'],
                app.config['OUTPUT_FOLDER']
            )
            
            output_path = generator.generate(data)
            filename = os.path.basename(output_path)
            
            logger.info(f"Document generated: {filename}")
            
            return jsonify({
                'status': 'success',
                'filename': filename,
                'download_url': f'/download/{filename}'
            }), 200
        
        except Exception as e:
            logger.error(f"Generation error: {str(e)}")
            return jsonify({
                'status': 'error',
                'message': f'Failed to generate document: {str(e)}'
            }), 500
    
    except Exception as e:
        logger.error(f"Generate error: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': f'Generation failed: {str(e)}'
        }), 500


@app.route('/download/<filename>')
def download_file(filename):
    """
    Download generated Annex A document.
    
    Args:
        filename: Name of the file to download
    
    Returns:
        File download or error message
    """
    logger.info(f"Download requested: {filename}")
    
    try:
        # Secure the filename to prevent path traversal attacks
        filename = secure_filename(filename)
        filepath = os.path.join(app.config['OUTPUT_FOLDER'], filename)
        
        # Check if file exists
        if not os.path.exists(filepath):
            logger.warning(f"File not found: {filepath}")
            return jsonify({
                'status': 'error',
                'message': 'File not found.'
            }), 404
        
        # Send file
        logger.info(f"Sending file: {filepath}")
        return send_file(
            filepath,
            mimetype='application/vnd.openxmlformats-officedocument.wordprocessingml.document',
            as_attachment=True,
            download_name=filename
        )
    
    except Exception as e:
        logger.error(f"Download error: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': f'Download failed: {str(e)}'
        }), 500


@app.errorhandler(413)
def request_entity_too_large(error):
    """
    Handle file too large error.
    
    Returns:
        JSON error response
    """
    logger.warning("File too large")
    return jsonify({
        'status': 'error',
        'message': 'File too large. Maximum file size is 16MB.'
    }), 413


@app.errorhandler(500)
def internal_server_error(error):
    """
    Handle internal server errors.
    
    Returns:
        JSON error response
    """
    logger.error(f"Internal server error: {error}")
    return jsonify({
        'status': 'error',
        'message': 'Internal server error. Please try again.'
    }), 500


if __name__ == '__main__':
    logger.info("Starting Flask application...")
    logger.info("Access the application at: http://localhost:5001")
    app.run(debug=True, host='0.0.0.0', port=5001)

