# Annex A - Trustee Undertaking Generator

Automated document generation system for Alternative Investment Fund (AIF) registration with SEBI.

## 📋 Overview

This web-based application automates the generation of "Annex A - Trustee Undertaking" documents by:
- Extracting data from Form A documents (.docx)
- Allowing users to verify and supplement the extracted information
- Generating properly formatted Annex A documents ready for SEBI submission

## ✨ Features

- **Intelligent Data Extraction**: Automatically extracts trust name, trustee details, and contact information from Form A documents
- **Smart Form Interface**: Pre-fills data and allows manual corrections
- **Instant Document Generation**: Creates compliant Annex A documents in seconds
- **Format Preservation**: Maintains all original formatting from the template
- **User-Friendly**: Clean, modern interface that requires no technical training

## 🎯 Benefits

- **Time Savings**: Reduce document generation from 15-30 minutes to under 5 minutes
- **Error Reduction**: Eliminate manual data entry errors
- **Scalability**: Process 10+ documents per hour (vs 2-4 manually)
- **Consistency**: 100% compliance with SEBI template requirements

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

### Installation

1. **Clone or download this repository**

2. **Install Python dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Verify template files are in place**
   - Ensure `docs/Annex A - Trustee Undertaking - Form A.docx` exists
   - This is your template with `[]` placeholders

### Running the Application

1. **Start the Flask server**
   ```bash
   cd backend
   python app.py
   ```

2. **Open your browser**
   Navigate to: `http://localhost:5000`

3. **Use the application**
   - Upload a Form A document (.docx)
   - Verify extracted data
   - Fill in additional details
   - Generate and download your Annex A document

## 📁 Project Structure

```
AIF-Autogen/
├── backend/
│   ├── __init__.py                 # Package initialization
│   ├── app.py                      # Flask application (main)
│   ├── document_extractor.py       # Data extraction logic
│   ├── document_generator.py       # Document generation logic
│   └── requirements.txt            # Python dependencies
├── templates/
│   └── index.html                  # Main web interface
├── static/
│   ├── css/
│   │   └── style.css              # Custom styling
│   └── js/
│       └── script.js              # Frontend logic
├── docs/
│   ├── Annex A - Trustee Undertaking - Form A.docx  # Template
│   └── Sigma Finstock Trust_Draft Form A_v4_17.01.25.docx  # Sample
├── uploads/                        # Temporary file uploads
├── outputs/                        # Generated documents
├── .gitignore                      # Git ignore rules
├── COMPLETE_PRD.md                 # Product Requirements Document
└── README.md                       # This file
```

## 🔧 How It Works

### 1. Upload Form A
- User uploads a Form A document (.docx format)
- System validates file type and size (max 16MB)

### 2. Data Extraction
- Python backend uses `python-docx` to parse the document
- Extracts trust name, trustee company, address, contact details
- Displays extracted data for user verification

### 3. Complete Details
- User verifies extracted data
- Fills in additional required fields:
  - Place of signing
  - Date of undertaking
  - Authorized signatory name and designation
  - Contact override (optional)

### 4. Generate Document
- System loads Annex A template
- Replaces all `[]` placeholders with actual data
- Preserves all original formatting
- Generates timestamped .docx file

### 5. Download
- User downloads the generated Annex A document
- Document is ready for SEBI submission

## 🧪 Testing

### Test with Sample Document

1. Start the application
2. Upload the sample file: `docs/Sigma Finstock Trust_Draft Form A_v4_17.01.25.docx`
3. Verify that data is extracted correctly
4. Fill in the form fields
5. Generate and download the document
6. Open in Microsoft Word to verify formatting

### Expected Extraction Results

From the sample document, the system should extract:
- Trust Name: Sigma Finstock Trust
- Trustee Company: Orbis Trusteeship Services Private Limited
- Trustee Address: Full registered office address
- Contact Person: Name from trustee section
- Phone Number: Mobile/direct line number
- Email: Email address from trustee section

## ⚙️ Configuration

### Template Customization

To use a different template:
1. Place your template in the `docs/` folder
2. Update the template path in `backend/app.py`:
   ```python
   app.config['TEMPLATE_PATH'] = 'path/to/your/template.docx'
   ```

### Placeholder Format

The template should use the following placeholder format:
- `[Trust Name]` - Will be replaced with trust name
- `Place: []` - Will be replaced with place
- `Date: []` - Will be replaced with date
- `Name: []` - Will be replaced with signatory name
- `Designation: []` - Will be replaced with designation
- `Contact No: []` - Will be replaced with contact number
- `Email ID: []` - Will be replaced with email

## 🔒 Security Considerations

- File uploads are limited to .docx format only
- Maximum file size is 16MB
- Filenames are sanitized to prevent path traversal attacks
- All user inputs are validated before processing

## 🐛 Troubleshooting

### Common Issues

**Issue**: "Template not found" error
- **Solution**: Ensure `docs/Annex A - Trustee Undertaking - Form A.docx` exists

**Issue**: Data extraction returns "Not found" for all fields
- **Solution**: Verify that Form A document has tables with the expected field labels

**Issue**: Generated document has missing placeholders
- **Solution**: Check that template uses the correct placeholder format with `[]`

**Issue**: Port 5000 already in use
- **Solution**: Change the port in `backend/app.py` or stop the conflicting service

### Logs

Check the terminal/console where Flask is running for detailed logs:
- Upload status
- Extraction results
- Generation progress
- Error messages

## 📊 Performance

- **Upload Processing**: < 5 seconds
- **Data Extraction**: 10-15 seconds
- **Document Generation**: < 5 seconds
- **Total Time**: 3-5 minutes (including user input)

## 🛣️ Roadmap

### Future Enhancements (v2.0+)
- User authentication and login
- Document history and tracking
- Batch processing (multiple documents)
- Email notifications
- Additional document templates
- API for third-party integrations
- Mobile app

## 📝 License

This project is proprietary software for internal use.

## 👥 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the logs in the terminal
3. Contact the development team

## 🙏 Acknowledgments

Built with:
- Flask (Python web framework)
- python-docx (Document processing)
- Bootstrap 5 (UI framework)
- Font Awesome (Icons)

---

**Version**: 1.0  
**Last Updated**: January 2025  
**Status**: Ready for localhost testing

