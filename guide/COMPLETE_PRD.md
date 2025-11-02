# Product Requirements Document
## Annex A - Trustee Undertaking Generator

**Version:** 1.0  
**Date:** January 2025  
**Status:** Ready for Implementation

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Project Context](#project-context)
3. [Technical Specifications](#technical-specifications)
4. [Implementation Plan](#implementation-plan)
5. [Testing & Deployment](#testing--deployment)
6. [Success Metrics](#success-metrics)

---

# Executive Summary

## Project Overview
Build a web-based automation system that generates "Annex A - Trustee Undertaking" documents required for Alternative Investment Fund (AIF) registration with SEBI. The system will extract data from uploaded Form A documents and combine it with user inputs to automatically generate compliant regulatory documents.

## Business Value
- **Time Savings**: Reduce document generation from 15-30 minutes to under 5 minutes
- **Error Reduction**: Eliminate manual data entry errors
- **Scalability**: Process 10+ documents per hour (vs 2-4 currently)
- **Cost Efficiency**: Reduce professional time spent on repetitive tasks

## Target Users
- Compliance Officers
- Legal Teams
- Regulatory Filing Teams
- Fund Administrators

## Timeline
- **MVP Development**: 2-3 weeks
- **Testing Phase**: 1 week
- **Deployment**: 1 week
- **Total**: 4-5 weeks to production

---

# Project Context

## 1. The Problem

### Current State: Manual Document Generation

The existing process for generating Annex A documents involves:

1. **Manual Data Reading**
   - Compliance officer opens Form A document (50-100 pages)
   - Manually searches for trust name, trustee details, contact information
   - Copies information to separate notes

2. **Manual Template Filling**
   - Opens blank Annex A template
   - Manually types in all extracted information
   - Fills in additional details (date, place, signatory)
   - Formats the document

3. **Review and Correction**
   - Reviews for typos and missing information
   - Makes corrections
   - Regenerates if needed

### Pain Points

| Problem | Impact | Frequency |
|---------|--------|-----------|
| Time-consuming | 15-30 minutes per document | Every client |
| Error-prone | Typos, wrong data, formatting issues | 20-30% of cases |
| Not scalable | Can't handle multiple clients simultaneously | Growth limited |
| Tedious work | Low job satisfaction for professionals | Daily |
| Inconsistent | Different formats, varying quality | Every document |

### Business Impact

**Operational Costs**
- Average 25 minutes per document × 50 documents/month = 20.8 hours/month
- At ₹2,000/hour professional cost = ₹41,600/month wasted on manual work

**Quality Issues**
- 20-30% require corrections
- Delays in SEBI submissions
- Risk of regulatory rejections
- Poor client experience

**Growth Constraints**
- Can't scale without hiring more staff
- Bottleneck in client onboarding
- Lost business opportunities

---

## 2. The Solution

### Automated Document Generation System

A web-based application that automates the entire Annex A generation process through three core capabilities:

#### **A. Intelligent Data Extraction**

**How it works:**
- User uploads Form A document (.docx)
- Python backend uses `python-docx` library to parse document
- System identifies tables and extracts:
  - Trust name (from applicant details table)
  - Trustee company name (from trustee section)
  - Trustee address (from trustee section)
  - Contact person name (from trustee contacts)
  - Phone number (from trustee contacts)
  - Email address (from trustee contacts)
- Displays extracted data for user verification

**Benefits:**
- Saves 10-15 minutes of manual reading
- 100% accurate extraction (no typos)
- Consistent data capture

#### **B. Smart Form Interface**

**How it works:**
- Shows extracted data in read-only fields for verification
- Allows corrections if extraction is incorrect
- Presents form for additional required information:
  - Place of signing (text input)
  - Date of undertaking (date picker, defaults to today)
  - Authorized signatory name (text input)
  - Designation (text input)
  - Contact override (optional, pre-filled from extraction)
  - Email override (optional, pre-filled from extraction)
- Real-time validation of required fields
- Clean, intuitive interface

**Benefits:**
- Only collect what's necessary
- Reduce user input time
- Prevent incomplete submissions

#### **C. Automated Document Generation**

**How it works:**
- Loads Annex A template from `docs/` folder
- Finds all placeholder fields marked with `[]`
- Replaces placeholders with actual data:
  - Trust name in subject line
  - Place, Date in signature block
  - Signatory name, Designation, Contact, Email
- Preserves all original formatting (fonts, spacing, styles)
- Generates new .docx file with timestamp
- Provides immediate download link

**Benefits:**
- Instant document generation (< 5 seconds)
- Perfect format compliance
- No manual formatting needed

---

## 3. Project Goals & Objectives

### Primary Goals

#### 1. Reduce Processing Time
- **From:** 15-30 minutes per document
- **To:** < 5 minutes per document
- **Improvement:** 70-80% reduction

#### 2. Eliminate Manual Errors
- **Current:** 20-30% documents require corrections
- **Target:** < 5% correction rate
- **Improvement:** 85%+ error reduction

#### 3. Ensure Format Consistency
- **Current:** Variable quality, manual formatting
- **Target:** 100% compliance with SEBI template
- **Improvement:** Perfect consistency

#### 4. Enable Scalability
- **Current:** 2-4 documents per hour per person
- **Target:** 10+ documents per hour per person
- **Improvement:** 3-5x throughput increase

### Secondary Goals

#### 1. Reusability
- System works for any AIF trust, not just specific clients
- Template-based approach allows easy updates
- Modular design for future enhancements

#### 2. User-Friendly Design
- Non-technical staff can use without training
- Clear instructions and error messages
- Intuitive workflow

#### 3. Easy Deployment
- Works on localhost for development/testing
- Deployable to cloud (Vercel) for production
- Minimal infrastructure requirements

#### 4. Maintainability
- Clean, well-documented code
- Modular architecture
- Easy to extend and modify

---

## 4. User Experience Flow

### Complete Workflow (9 Steps)

```
1. User opens web application
   ↓
2. User uploads Form A document (.docx file)
   ↓
3. System processes and extracts data (10-15 seconds)
   ↓
4. System displays extracted trust and trustee information
   ↓
5. User reviews extracted data (can correct if needed)
   ↓
6. User fills in additional required fields:
   - Place of signing
   - Date of undertaking  
   - Authorized signatory name
   - Designation
   ↓
7. User clicks "Generate Annex A" button
   ↓
8. System generates document (< 5 seconds)
   ↓
9. User downloads properly formatted Annex A document
   ↓
✓ Document ready for SEBI submission
```

### Time Breakdown

| Step | Old Process | New Process | Time Saved |
|------|-------------|-------------|------------|
| Read Form A | 10-15 min | 15 sec | 10-14.75 min |
| Extract data | N/A | Auto | N/A |
| Open template | 1 min | Auto | 1 min |
| Fill data | 5-10 min | 2 min | 3-8 min |
| Format check | 2-5 min | Auto | 2-5 min |
| **TOTAL** | **18-31 min** | **3-5 min** | **16-27 min** |

---

## 5. Use Cases

### Use Case 1: New AIF Registration

**Actors:** Compliance Officer, Legal Team  
**Frequency:** 10-15 times per month  
**Priority:** High

**Scenario:**
A new client (e.g., "ABC Investment Trust") needs to register with SEBI as an Alternative Investment Fund.

**Pre-conditions:**
- Client has provided completed Form A document
- Compliance officer has access to the system

**Flow:**
1. Compliance officer receives Form A from client via email
2. Officer opens Annex A Generator web application
3. Officer uploads Form A document
4. System extracts and displays: "ABC Investment Trust", "XYZ Trusteeship Services", trustee contact details
5. Officer verifies extracted data (all correct)
6. Officer enters: Place = "Mumbai", Date = "Today", Signatory = "John Doe", Designation = "Authorized Signatory"
7. Officer clicks "Generate"
8. System generates Annex A in 5 seconds
9. Officer downloads document
10. Officer submits Annex A along with Form A to SEBI

**Post-conditions:**
- Annex A document generated and ready for submission
- Total time: 3-4 minutes (vs 20-30 minutes manually)

**Success Metrics:**
- Document generated successfully: ✓
- All placeholders filled correctly: ✓
- Format matches SEBI requirements: ✓
- Time under 5 minutes: ✓

---

### Use Case 2: Document Correction After Rejection

**Actors:** Compliance Officer  
**Frequency:** 2-5 times per month  
**Priority:** Medium

**Scenario:**
SEBI rejects a submission because there's an error in the Annex A (wrong signatory name was used).

**Pre-conditions:**
- Original Form A document available
- Correction details known

**Flow:**
1. Officer receives rejection from SEBI
2. Officer identifies error: Wrong signatory name
3. Officer opens Annex A Generator
4. Officer uploads original Form A (or uses cached data)
5. System extracts same trust/trustee data
6. Officer enters corrected signatory name: "Jane Smith" instead of "John Doe"
7. Officer keeps other fields same
8. Officer clicks "Generate"
9. System generates corrected Annex A
10. Officer downloads and resubmits to SEBI

**Post-conditions:**
- Corrected Annex A generated
- Resubmission completed same day

**Success Metrics:**
- Quick correction: < 3 minutes
- No cascading errors
- Clean resubmission

---

### Use Case 3: Bulk Processing

**Actors:** Compliance Team  
**Frequency:** During busy periods (quarter-end)  
**Priority:** High

**Scenario:**
Team has 10 new AIF registrations to process in one day.

**Flow:**
1. Team lead distributes 10 Form A documents among 2 officers
2. Each officer processes 5 documents using the system
3. Each document takes 4 minutes average
4. Officer 1 completes 5 documents in 20 minutes
5. Officer 2 completes 5 documents in 20 minutes
6. All 10 Annex A documents ready within 30 minutes total

**Comparison:**
- **Manual:** 10 docs × 25 min = 250 minutes = 4.2 hours
- **Automated:** 10 docs × 4 min = 40 minutes = 0.7 hours
- **Savings:** 3.5 hours (84% faster)

---

## 6. Scope Definition

### In Scope ✅

**Core Features:**
- Upload Form A documents (.docx format only)
- Extract trust name, trustee details, contact information
- Display extracted data for verification
- Allow manual corrections to extracted data
- Web form to collect additional inputs (place, date, signatory details)
- Validate all required fields before generation
- Generate Annex A document matching exact template format
- Download generated document instantly
- Error handling with user-friendly messages

**Deployment:**
- Local development environment setup
- Localhost testing
- Cloud deployment on Vercel for production

**Documentation:**
- User guide for compliance officers
- Technical documentation for developers
- README with setup instructions

### Out of Scope ❌ (Future Enhancements)

**Not Included in v1.0:**
- User authentication/login system
- Database to store generation history
- Multiple template support (only Annex A)
- Batch processing (upload multiple Form A files at once)
- Email functionality (send generated docs via email)
- Document versioning and change tracking
- Audit trails and compliance logs
- Integration with other systems (CRM, DMS)
- Mobile app
- API access for third-party integrations
- Support for other document formats (PDF, RTF)

**Why Excluded:**
These features add complexity without addressing the core problem. They can be added iteratively based on user feedback and actual needs.

---

# Technical Specifications

## 1. System Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────┐
│                    USER BROWSER                      │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐   │
│  │   HTML     │  │    CSS     │  │ JavaScript │   │
│  │  (Form UI) │  │ (Styling)  │  │  (Logic)   │   │
│  └────────────┘  └────────────┘  └────────────┘   │
└────────────────────────┬────────────────────────────┘
                         │ HTTP/AJAX
                         ↓
┌─────────────────────────────────────────────────────┐
│              FLASK BACKEND (Python)                  │
│  ┌──────────────────────────────────────────────┐  │
│  │          app.py (Main Application)            │  │
│  │  • Route: /upload (POST)                      │  │
│  │  • Route: /generate (POST)                    │  │
│  │  • Route: /download/<file> (GET)              │  │
│  └──────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────┐  │
│  │    document_extractor.py (Extraction Logic)   │  │
│  │  • Parse Form A document                      │  │
│  │  • Extract trust and trustee data             │  │
│  │  • Return structured JSON                     │  │
│  └──────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────┐  │
│  │   document_generator.py (Generation Logic)    │  │
│  │  • Load template from docs/                   │  │
│  │  • Replace placeholders with data             │  │
│  │  • Generate final document                    │  │
│  └──────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
                         │
                         ↓
┌─────────────────────────────────────────────────────┐
│                  FILE SYSTEM                         │
│  • docs/Annex_A_Template.docx (template)            │
│  • uploads/ (temporary Form A storage)               │
│  • outputs/ (generated Annex A files)                │
└─────────────────────────────────────────────────────┘
```

---

## 2. Technology Stack

### Backend
- **Language:** Python 3.9+
- **Framework:** Flask 3.0.0
- **Document Processing:** python-docx 1.1.0
- **File Handling:** Werkzeug 3.0.1

### Frontend
- **Markup:** HTML5
- **Styling:** CSS3 with Bootstrap 5 (CDN)
- **Scripting:** Vanilla JavaScript (ES6+)
- **Icons:** Font Awesome 6 (CDN)

### Deployment
- **Local:** Python built-in server
- **Production:** Vercel (frontend + serverless functions)
- **Alternative:** Railway/Render for backend

### Development Tools
- **IDE:** Cursor AI IDE
- **Version Control:** Git
- **Package Manager:** pip (Python)

---

## 3. Data Models

### Extracted Data Structure
```json
{
  "trust_name": "string",
  "trustee_company": "string",
  "trustee_address": "string",
  "contact_person": "string",
  "phone_number": "string",
  "email": "string"
}
```

### User Input Data Structure
```json
{
  "place": "string (required)",
  "date": "string YYYY-MM-DD (required)",
  "signatory_name": "string (required)",
  "designation": "string (required)",
  "contact_override": "string (optional)",
  "email_override": "string (optional)"
}
```

### Complete Generation Data
```json
{
  "trust_name": "string",
  "place": "string",
  "date": "string",
  "signatory_name": "string",
  "designation": "string",
  "contact_no": "string",
  "email_id": "string"
}
```

---

## 4. API Specifications

### Endpoint 1: Upload Form A

**Route:** `POST /upload`

**Request:**
- Content-Type: `multipart/form-data`
- Body: File upload (key: `form_a_file`)

**Response (Success):**
```json
{
  "status": "success",
  "data": {
    "trust_name": "Sigma Finstock Trust",
    "trustee_company": "Orbis Trusteeship Services Private Limited",
    "trustee_address": "4A, Ocus Technopolis, Sector 54...",
    "contact_person": "Ashwani Kumar",
    "phone_number": "+91 9871554457",
    "email": "trusteeship@orbisfinancial.in"
  }
}
```

**Response (Error):**
```json
{
  "status": "error",
  "message": "Invalid file format. Please upload .docx file."
}
```

---

### Endpoint 2: Generate Document

**Route:** `POST /generate`

**Request:**
```json
{
  "trust_name": "Sigma Finstock Trust",
  "place": "Mumbai",
  "date": "2025-01-17",
  "signatory_name": "Ashwani Kumar",
  "designation": "Authorized Signatory",
  "contact_no": "+91 9871554457",
  "email_id": "trusteeship@orbisfinancial.in"
}
```

**Response (Success):**
```json
{
  "status": "success",
  "filename": "Annex_A_20250117_143052.docx",
  "download_url": "/download/Annex_A_20250117_143052.docx"
}
```

**Response (Error):**
```json
{
  "status": "error",
  "message": "Failed to generate document. Please try again."
}
```

---

### Endpoint 3: Download File

**Route:** `GET /download/<filename>`

**Response:**
- Content-Type: `application/vnd.openxmlformats-officedocument.wordprocessingml.document`
- Content-Disposition: `attachment; filename="<filename>"`
- Body: Binary file data

---

## 5. File Structure

```
annex-a-generator/
├── backend/
│   ├── __init__.py
│   ├── app.py                      # Flask application (main)
│   ├── document_extractor.py       # Extraction logic
│   ├── document_generator.py       # Generation logic
│   ├── config.py                   # Configuration settings
│   └── requirements.txt            # Python dependencies
├── templates/
│   └── index.html                  # Main web interface
├── static/
│   ├── css/
│   │   └── style.css              # Custom styling
│   └── js/
│       └── script.js              # Frontend logic
├── docs/
│   ├── Annex_A_Template.docx      # Template document
│   └── Sigma_Finstock_Sample.docx # Sample Form A
├── uploads/                        # Temporary uploads (auto-created)
├── outputs/                        # Generated documents (auto-created)
├── .gitignore
├── README.md
└── vercel.json                    # Vercel configuration (optional)
```

---

# Implementation Plan

## Phase 1: Project Setup (Day 1)

### Step 1.1: Initialize Project Structure

**Action Items:**
1. Create project folder: `annex-a-generator`
2. Create subdirectories:
   ```bash
   mkdir -p backend templates static/css static/js docs uploads outputs
   ```
3. Place reference documents in `docs/` folder:
   - `Annex_A_Template.docx`
   - `Sigma_Finstock_Sample.docx`

**Deliverable:** Empty project structure ready

---

### Step 1.2: Create Requirements File

**File:** `backend/requirements.txt`

**Content:**
```
flask==3.0.0
python-docx==1.1.0
werkzeug==3.0.1
```

**Action:** Create file with above content

**Cursor Prompt:**
```
Create a requirements.txt file in the backend folder with:
- flask version 3.0.0
- python-docx version 1.1.0  
- werkzeug version 3.0.1
```

**Deliverable:** requirements.txt file created

---

### Step 1.3: Install Dependencies

**Action Items:**
```bash
cd backend
pip install -r requirements.txt
cd ..
```

**Verification:**
```bash
python -c "import flask; import docx; print('Dependencies installed successfully')"
```

**Deliverable:** All Python packages installed

---

## Phase 2: Backend Development (Days 2-5)

### Step 2.1: Build Document Extractor

**File:** `backend/document_extractor.py`

**Cursor Prompt:**
```
Create a DocumentExtractor class in document_extractor.py with the following:

Class: DocumentExtractor
- Method: __init__(self, file_path)
  - Accept docx file path
  - Load document using python-docx

- Method: extract_data(self) -> dict
  - Parse ALL tables in the document
  - Look for these specific fields (case-insensitive matching):
    * "Name of Applicant" or "Name of the Trust" → trust_name
    * "Name of the Trustee Company" → trustee_company
    * "Registered Office Address" (in trustee section) → trustee_address
    * "Name of Contact Person" (in trustee section) → contact_person
    * "Mobile number" or "Direct Line Number" → phone_number
    * "Email" (in trustee section) → email
  
  - Return dictionary with extracted values
  - If field not found, set value to None
  - Handle missing data gracefully

- Method: _find_in_table(self, table, label) -> str
  - Helper method to search for label in table
  - Return corresponding value
  - Case-insensitive matching
  - Strip whitespace

Implementation notes:
- Iterate through all tables using document.tables
- Check both columns in each row for label match
- Clean extracted text (strip whitespace, remove extra spaces)
- Add logging for debugging
- Handle edge cases (empty cells, merged cells)

Example table structure in Form A:
| Field Label          | Field Value           |
|---------------------|-----------------------|
| Name of Applicant   | Sigma Finstock Trust  |

Return format:
{
  "trust_name": "Sigma Finstock Trust",
  "trustee_company": "Orbis Trusteeship Services Private Limited",
  "trustee_address": "4A, Ocus Technopolis...",
  "contact_person": "Ashwani Kumar",
  "phone_number": "+91 9871554457",
  "email": "trusteeship@orbisfinancial.in"
}
```

**Testing:**
```python
# Test file
from document_extractor import DocumentExtractor

extractor = DocumentExtractor('docs/Sigma_Finstock_Sample.docx')
data = extractor.extract_data()
print(data)
```

**Deliverable:** Working extraction logic that returns correct data from sample document

---

### Step 2.2: Build Document Generator

**File:** `backend/document_generator.py`

**Cursor Prompt:**
```
Create a DocumentGenerator class in document_generator.py with the following:

Class: DocumentGenerator
- Method: __init__(self, template_path, output_dir)
  - Accept path to Annex A template
  - Accept output directory path
  - Load template using python-docx

- Method: generate(self, data: dict) -> str
  - Accept data dictionary with keys:
    * trust_name
    * place
    * date
    * signatory_name
    * designation
    * contact_no
    * email_id
  
  - Process document:
    1. Iterate through all paragraphs
    2. Find text containing [] placeholders
    3. Replace placeholders:
       - "Place: []" → "Place: {place}"
       - "Date: []" → "Date: {date}"
       - "Name: []" → "Name: {signatory_name}"
       - "Designation: []" → "Designation: {designation}"
       - "Contact No: []" → "Contact No: {contact_no}"
       - "Email ID: []" → "Email ID: {email_id}"
    4. Also replace trust name in subject line
    5. PRESERVE all formatting (fonts, sizes, bold, italic, spacing)
  
  - Save generated document:
    * Filename: Annex_A_{timestamp}.docx
    * Location: output_dir
  
  - Return: Full path to generated file

- Method: _replace_text_in_paragraph(self, paragraph, old_text, new_text)
  - Helper to replace text while preserving formatting
  - Use run-level replacement (not paragraph.text = ...)
  - Maintain all character formatting

Implementation notes:
- DO NOT use paragraph.text = ... (loses formatting)
- Instead, iterate through runs and replace text
- Handle text split across multiple runs
- Generate timestamp: datetime.now().strftime('%Y%m%d_%H%M%S')
- Create output directory if not exists
- Add error handling for file operations

Formatting preservation is CRITICAL - this is a regulatory document.
```

**Testing:**
```python
# Test file
from document_generator import DocumentGenerator
from datetime import datetime

test_data = {
    "trust_name": "Sigma Finstock Trust",
    "place": "Mumbai",
    "date": datetime.now().strftime('%d-%m-%Y'),
    "signatory_name": "Ashwani Kumar",
    "designation": "Authorized Signatory",
    "contact_no": "+91 9871554457",
    "email_id": "trusteeship@orbisfinancial.in"
}

generator = DocumentGenerator('docs/Annex_A_Template.docx', 'outputs')
output_file = generator.generate(test_data)
print(f"Generated: {output_file}")
```

**Deliverable:** Working generator that creates properly formatted Annex A documents

---

### Step 2.3: Build Flask Application

**File:** `backend/app.py`

**Cursor Prompt:**
```
Create a Flask application in app.py with the following:

Setup:
- Import Flask, request, send_file, jsonify
- Import DocumentExtractor, DocumentGenerator
- Import os, datetime
- Set upload folder: 'uploads'
- Set output folder: 'outputs'
- Set max upload size: 16MB
- Set allowed extension: .docx

Configuration:
- Create uploads/ and outputs/ folders if they don't exist
- Configure Flask app

Routes:

1. Route: GET /
   - Render index.html template
   - Return: HTML page

2. Route: POST /upload
   - Accept file upload (key: 'form_a_file')
   - Validate:
     * File exists
     * File has .docx extension
     * File size < 16MB
   - Save file to uploads/ with timestamp
   - Create DocumentExtractor instance
   - Extract data
   - Return JSON:
     Success: {"status": "success", "data": {extracted_data}}
     Error: {"status": "error", "message": "error description"}
   - Handle exceptions gracefully

3. Route: POST /generate
   - Accept JSON data with all required fields
   - Validate all required fields present:
     * trust_name
     * place
     * date
     * signatory_name
     * designation
     * contact_no
     * email_id
   - Create DocumentGenerator instance
   - Generate document
   - Return JSON:
     Success: {"status": "success", "filename": "...", "download_url": "..."}
     Error: {"status": "error", "message": "error description"}
   - Handle exceptions gracefully

4. Route: GET /download/<filename>
   - Validate filename (no path traversal)
   - Check file exists in outputs/
   - Send file with proper headers:
     * Content-Type: application/vnd.openxmlformats-officedocument.wordprocessingml.document
     * Content-Disposition: attachment
   - Return 404 if file not found
   - Handle exceptions

Helper functions:
- allowed_file(filename): Check if extension is .docx
- secure_filename_custom(filename): Sanitize filename

Error handling:
- Try-except blocks for all operations
- Log errors for debugging
- Return user-friendly error messages
- Don't expose internal errors to users

Main:
- if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

Add proper logging throughout the application.
```

**Testing:**
```bash
# Start the server
python backend/app.py

# Test in browser
http://localhost:5000

# Should see index.html (empty for now)
```

**Deliverable:** Working Flask backend with all routes functional

---

## Phase 3: Frontend Development (Days 6-8)

### Step 3.1: Build HTML Interface

**File:** `templates/index.html`

**Cursor Prompt:**
```
Create a modern, professional HTML page in templates/index.html with:

Structure:
<!DOCTYPE html>
<html lang="en">
<head>
    - Meta tags (charset, viewport)
    - Title: "Annex A Generator - Trustee Undertaking"
    - Bootstrap 5 CSS CDN
    - Font Awesome 6 CDN
    - Custom CSS: /static/css/style.css
</head>
<body>
    <div class="container">
        
        <!-- Header -->
        <header class="app-header">
            <h1>Annex A - Trustee Undertaking Generator</h1>
            <p>Automated document generation for AIF registration</p>
        </header>

        <!-- Section 1: Upload Form A -->
        <section id="upload-section" class="card">
            <div class="card-header">
                <h2>Step 1: Upload Form A Document</h2>
            </div>
            <div class="card-body">
                <form id="upload-form">
                    <div class="mb-3">
                        <label for="form-a-file" class="form-label">
                            Select Form A Document (.docx only)
                        </label>
                        <input type="file" 
                               id="form-a-file" 
                               name="form_a_file"
                               class="form-control" 
                               accept=".docx" 
                               required>
                    </div>
                    <button type="submit" class="btn btn-primary">
                        <i class="fas fa-upload"></i> Upload and Extract Data
                    </button>
                    <div id="upload-spinner" class="spinner-border text-primary d-none" 
                         role="status">
                        <span class="visually-hidden">Processing...</span>
                    </div>
                </form>
                <div id="upload-message" class="mt-3"></div>
            </div>
        </section>

        <!-- Section 2: Extracted Data Preview (hidden initially) -->
        <section id="preview-section" class="card d-none">
            <div class="card-header bg-success text-white">
                <h2>Step 2: Verify Extracted Data</h2>
            </div>
            <div class="card-body">
                <div class="alert alert-success">
                    <i class="fas fa-check-circle"></i> 
                    Data extracted successfully! Please verify below.
                </div>
                <div class="row">
                    <div class="col-md-6 mb-3">
                        <label class="form-label fw-bold">Trust Name:</label>
                        <p id="preview-trust-name" class="form-control-plaintext border p-2 bg-light"></p>
                    </div>
                    <div class="col-md-6 mb-3">
                        <label class="form-label fw-bold">Trustee Company:</label>
                        <p id="preview-trustee-company" class="form-control-plaintext border p-2 bg-light"></p>
                    </div>
                    <div class="col-md-12 mb-3">
                        <label class="form-label fw-bold">Trustee Address:</label>
                        <p id="preview-trustee-address" class="form-control-plaintext border p-2 bg-light"></p>
                    </div>
                    <div class="col-md-4 mb-3">
                        <label class="form-label fw-bold">Contact Person:</label>
                        <p id="preview-contact-person" class="form-control-plaintext border p-2 bg-light"></p>
                    </div>
                    <div class="col-md-4 mb-3">
                        <label class="form-label fw-bold">Phone Number:</label>
                        <p id="preview-phone" class="form-control-plaintext border p-2 bg-light"></p>
                    </div>
                    <div class="col-md-4 mb-3">
                        <label class="form-label fw-bold">Email:</label>
                        <p id="preview-email" class="form-control-plaintext border p-2 bg-light"></p>
                    </div>
                </div>
            </div>
        </section>

        <!-- Section 3: Additional Details Form (hidden initially) -->
        <section id="details-section" class="card d-none">
            <div class="card-header">
                <h2>Step 3: Enter Additional Details</h2>
            </div>
            <div class="card-body">
                <form id="details-form">
                    <div class="row">
                        <div class="col-md-6 mb-3">
                            <label for="place" class="form-label">
                                Place <span class="text-danger">*</span>
                            </label>
                            <input type="text" 
                                   id="place" 
                                   class="form-control" 
                                   placeholder="e.g., Mumbai"
                                   required>
                        </div>
                        <div class="col-md-6 mb-3">
                            <label for="date" class="form-label">
                                Date <span class="text-danger">*</span>
                            </label>
                            <input type="date" 
                                   id="date" 
                                   class="form-control" 
                                   required>
                        </div>
                        <div class="col-md-6 mb-3">
                            <label for="signatory-name" class="form-label">
                                Authorized Signatory Name <span class="text-danger">*</span>
                            </label>
                            <input type="text" 
                                   id="signatory-name" 
                                   class="form-control" 
                                   placeholder="e.g., Ashwani Kumar"
                                   required>
                        </div>
                        <div class="col-md-6 mb-3">
                            <label for="designation" class="form-label">
                                Designation <span class="text-danger">*</span>
                            </label>
                            <input type="text" 
                                   id="designation" 
                                   class="form-control" 
                                   placeholder="e.g., Authorized Signatory"
                                   required>
                        </div>
                        <div class="col-md-6 mb-3">
                            <label for="contact-no" class="form-label">
                                Contact Number <span class="text-muted">(Optional Override)</span>
                            </label>
                            <input type="text" 
                                   id="contact-no" 
                                   class="form-control" 
                                   placeholder="Pre-filled from Form A">
                        </div>
                        <div class="col-md-6 mb-3">
                            <label for="email-id" class="form-label">
                                Email ID <span class="text-muted">(Optional Override)</span>
                            </label>
                            <input type="email" 
                                   id="email-id" 
                                   class="form-control" 
                                   placeholder="Pre-filled from Form A">
                        </div>
                    </div>
                    <button type="submit" class="btn btn-success btn-lg" id="generate-btn">
                        <i class="fas fa-file-alt"></i> Generate Annex A Document
                    </button>
                    <div id="generate-spinner" class="spinner-border text-success d-none" 
                         role="status">
                        <span class="visually-hidden">Generating...</span>
                    </div>
                </form>
                <div id="generate-message" class="mt-3"></div>
            </div>
        </section>

        <!-- Section 4: Download Link (hidden initially) -->
        <section id="download-section" class="card d-none">
            <div class="card-header bg-primary text-white">
                <h2>Step 4: Download Generated Document</h2>
            </div>
            <div class="card-body text-center">
                <div class="alert alert-success">
                    <i class="fas fa-check-circle fa-3x mb-3"></i>
                    <h4>Document Generated Successfully!</h4>
                    <p>Your Annex A document is ready for download.</p>
                </div>
                <a href="#" id="download-link" class="btn btn-primary btn-lg" download>
                    <i class="fas fa-download"></i> Download Annex A
                </a>
                <button class="btn btn-secondary btn-lg" onclick="location.reload()">
                    <i class="fas fa-redo"></i> Generate Another Document
                </button>
            </div>
        </section>

    </div>

    <!-- Scripts -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    <script src="/static/js/script.js"></script>
</body>
</html>

Make it responsive, clean, and professional looking.
Use Bootstrap classes for styling.
Include Font Awesome icons for visual appeal.
```

**Deliverable:** Complete HTML interface with all sections

---

### Step 3.2: Build JavaScript Logic

**File:** `static/js/script.js`

**Cursor Prompt:**
```
Create JavaScript in static/js/script.js with the following functionality:

Global Variables:
- let extractedData = null; // Store extracted data

1. Initialize on page load:
   - Set today's date in date input field
   - Add event listeners

2. Handle Upload Form Submission:
   document.getElementById('upload-form').addEventListener('submit', async (e) => {
       - Prevent default form submission
       - Get file from input
       - Validate file selected
       - Show spinner, hide button
       - Create FormData object
       - Send AJAX POST to /upload
       - On success:
           * Store extracted data globally
           * Populate preview section with data
           * Show preview section
           * Pre-fill contact number and email in details form
           * Show details section
           * Show success message
       - On error:
           * Show error message in red
       - Finally:
           * Hide spinner, show button
   });

3. Handle Generate Form Submission:
   document.getElementById('details-form').addEventListener('submit', async (e) => {
       - Prevent default form submission
       - Get all form values
       - Validate required fields
       - Combine extracted data + form inputs
       - Create complete data object
       - Show spinner, disable button
       - Send AJAX POST to /generate with JSON data
       - On success:
           * Get download URL from response
           * Set download link href
           * Show download section
           * Hide details section
           * Show success message
       - On error:
           * Show error message in red
       - Finally:
           * Hide spinner, enable button
   });

4. Helper Functions:
   - showMessage(elementId, message, type)
     * Display message in specified element
     * type: 'success' (green) or 'error' (red)
     * Add appropriate Bootstrap classes
   
   - clearMessage(elementId)
     * Clear message from element
   
   - validateForm()
     * Check all required fields filled
     * Return true/false

5. Set default date to today:
   document.getElementById('date').valueAsDate = new Date();

Error handling:
- Try-catch blocks for all async operations
- Network error handling
- User-friendly error messages
- Console logging for debugging

Use modern JavaScript:
- async/await for promises
- arrow functions
- template literals
- destructuring where appropriate

Make AJAX calls using fetch API:
- Proper headers (Content-Type: multipart/form-data for upload, application/json for generate)
- Handle response status codes
- Parse JSON responses
```

**Deliverable:** Working JavaScript that handles all user interactions

---

### Step 3.3: Build CSS Styling

**File:** `static/css/style.css`

**Cursor Prompt:**
```
Create professional CSS styling in static/css/style.css with:

Color Scheme:
- Primary: #1e40af (Navy blue)
- Success: #10b981 (Green)
- Danger: #ef4444 (Red)
- Light: #f3f4f6 (Light gray)
- Dark: #1f2937 (Dark gray)

Global Styles:
body {
    - Background: Light gradient or solid #f3f4f6
    - Font: System fonts (Inter, Segoe UI, etc.)
    - Padding top: 2rem
}

.container {
    - Max width: 900px
    - Margin: auto
    - Padding bottom: 3rem
}

Header (.app-header):
    - Background: Linear gradient (primary colors)
    - Color: White
    - Padding: 2rem
    - Border radius: 10px
    - Text align: center
    - Box shadow: medium
    - Margin bottom: 2rem

Card Sections (.card):
    - Background: White
    - Border radius: 10px
    - Box shadow: subtle
    - Margin bottom: 2rem
    - Border: 1px solid light gray

Card Header (.card-header):
    - Background: Light gradient
    - Padding: 1.5rem
    - Font weight: bold
    - Border bottom: 2px solid primary

Card Body (.card-body):
    - Padding: 2rem

Buttons:
    - Border radius: 6px
    - Padding: 12px 24px
    - Font weight: 600
    - Transition: all 0.3s
    - Box shadow on hover
    
.btn-primary:
    - Hover: Darker shade, transform scale(1.02)

.btn-success:
    - Hover: Darker shade, transform scale(1.02)

Form Inputs:
    - Border radius: 6px
    - Padding: 10px 14px
    - Border: 1.5px solid #d1d5db
    - Focus: Border color primary, box shadow

Spinners:
    - Margin left: 1rem
    - Vertical align: middle

Success Message (.alert-success):
    - Background: Light green
    - Border: Green
    - Color: Dark green
    - Border radius: 8px

Error Message (.alert-danger):
    - Background: Light red
    - Border: Red
    - Color: Dark red
    - Border radius: 8px

Preview Section:
.form-control-plaintext.border:
    - Background: #f9fafb
    - Border radius: 6px
    - Font size: 0.95rem

Hidden Class:
.d-none {
    display: none !important;
}

Responsive Design:
@media (max-width: 768px):
    - Adjust container padding
    - Stack columns
    - Reduce font sizes
    - Adjust button sizes

Animations:
- Fade in for sections appearing
- Smooth transitions for all interactive elements
- Pulse effect for success indicators

Add hover effects, focus states, and smooth transitions throughout.
Make it feel modern and polished.
```

**Deliverable:** Complete CSS with professional styling

---

## Phase 4: Testing & Validation (Days 9-10)

### Step 4.1: Unit Testing

**Test Document Extractor:**
```python
# Create test_extractor.py
from backend.document_extractor import DocumentExtractor

def test_extraction():
    extractor = DocumentExtractor('docs/Sigma_Finstock_Sample.docx')
    data = extractor.extract_data()
    
    assert data['trust_name'] == 'Sigma Finstock Trust'
    assert data['trustee_company'] == 'Orbis Trusteeship Services Private Limited'
    assert data['email'] is not None
    print("✓ Extraction test passed")

test_extraction()
```

**Test Document Generator:**
```python
# Create test_generator.py
from backend.document_generator import DocumentGenerator
from datetime import datetime

def test_generation():
    test_data = {
        "trust_name": "Test Trust",
        "place": "Mumbai",
        "date": "17-01-2025",
        "signatory_name": "John Doe",
        "designation": "Director",
        "contact_no": "+91 1234567890",
        "email_id": "test@example.com"
    }
    
    generator = DocumentGenerator('docs/Annex_A_Template.docx', 'outputs')
    output_file = generator.generate(test_data)
    
    assert os.path.exists(output_file)
    print(f"✓ Generation test passed: {output_file}")

test_generation()
```

**Deliverable:** All unit tests passing

---

### Step 4.2: Integration Testing

**Complete Workflow Test:**

1. Start Flask server: `python backend/app.py`
2. Open browser: `http://localhost:5000`
3. Upload `docs/Sigma_Finstock_Sample.docx`
4. Verify extracted data displays correctly
5. Fill in additional fields:
   - Place: Mumbai
   - Date: Today
   - Signatory: Ashwani Kumar
   - Designation: Authorized Signatory
6. Click Generate
7. Download document
8. Open in Word and verify:
   - All placeholders filled
   - Formatting preserved
   - Trust name correct

**Test Checklist:**
- [ ] File upload works
- [ ] Extraction displays correct data
- [ ] Form validation works
- [ ] Generation completes successfully
- [ ] Download link works
- [ ] Document format is correct
- [ ] Error handling works for invalid files
- [ ] Error handling works for missing fields

**Deliverable:** Complete workflow tested and verified

---

### Step 4.3: User Acceptance Testing

**Create Test Scenarios:**

**Scenario 1: Happy Path**
- Upload valid Form A
- All data extracted correctly
- Fill required fields
- Generate successfully
- Download works

**Scenario 2: Partial Extraction**
- Upload Form A with missing trustee info
- Some fields show "Not found"
- User manually enters missing data
- Generate successfully

**Scenario 3: Invalid File**
- Upload .pdf file
- See error message
- Upload .docx file
- Works correctly

**Scenario 4: Missing Required Fields**
- Upload Form A successfully
- Try to generate without filling date
- See validation error
- Fill all fields
- Generate successfully

**Deliverable:** All test scenarios pass

---

## Phase 5: Documentation (Day 11)

### Step 5.1: Create README

**File:** `README.md`

**Content:**
```markdown
# Annex A - Trustee Undertaking Generator

Automated document generation system for AIF registration with SEBI.

## Features
- Upload Form A documents
- Automatic data extraction
- Smart form interface
- Instant document generation
- Download ready-to-submit documents

## Installation

1. Clone repository
2. Install dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```
3. Place template in `docs/Annex_A_Template.docx`

## Usage

1. Start server:
   ```bash
   python backend/app.py
   ```
2. Open browser: `http://localhost:5000`
3. Follow on-screen instructions

## Requirements
- Python 3.9+
- Flask 3.0.0
- python-docx 1.1.0

## Project Structure
[Include folder structure]

## Support
[Contact information]
```

---

### Step 5.2: Create User Guide

**File:** `USER_GUIDE.md`

**Content:**
- Step-by-step instructions with screenshots
- Common issues and solutions
- Tips for best results
- FAQ section

---

# Testing & Deployment

## Local Testing

### Environment Setup
```bash
# Install dependencies
cd backend
pip install -r requirements.txt

# Create required directories
mkdir -p uploads outputs

# Place template
cp your_template.docx docs/Annex_A_Template.docx
```

### Running Locally
```bash
# Start Flask server
python backend/app.py

# Access in browser
http://localhost:5000
```

### Test Checklist
- [ ] Upload works with sample document
- [ ] Extraction shows correct data
- [ ] Form accepts user input
- [ ] Generation completes in < 10 seconds
- [ ] Download link works
- [ ] Generated document format is correct
- [ ] Error messages display properly
- [ ] Works on Chrome, Firefox, Safari

---

## Deployment to Vercel

### Option A: Frontend + Serverless Backend

**File:** `vercel.json`
```json
{
  "version": 2,
  "builds": [
    {
      "src": "backend/app.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "backend/app.py"
    }
  ]
}
```

**Steps:**
1. Install Vercel CLI: `npm install -g vercel`
2. Login: `vercel login`
3. Deploy: `vercel --prod`

### Option B: Split Deployment (Recommended)

**Frontend on Vercel:**
- Deploy static files (HTML, CSS, JS)
- Fast CDN delivery

**Backend on Railway/Render:**
- Deploy Flask application
- Better for Python serverless functions
- Update API endpoints in JavaScript

---

## Production Considerations

### Security
- Add file size limits
- Validate file types strictly
- Sanitize all inputs
- Add rate limiting
- Use HTTPS only

### Performance
- Enable gzip compression
- Add caching headers
- Optimize document processing
- Consider async processing for large files

### Monitoring
- Add logging (file, cloud service)
- Track generation success rate
- Monitor error rates
- Set up alerts for failures

### Maintenance
- Regular dependency updates
- Backup template files
- Clean up old generated files
- Monitor disk space

---

# Success Metrics

## Key Performance Indicators (KPIs)

### Efficiency Metrics
| Metric | Target | How to Measure |
|--------|--------|----------------|
| Processing Time | < 5 minutes | Time from upload to download |
| Extraction Accuracy | > 95% | Correct fields / total fields |
| Generation Success | > 99% | Successful generations / attempts |
| Error Rate | < 5% | Failed generations / total attempts |

### Business Metrics
| Metric | Current | Target | Improvement |
|--------|---------|--------|-------------|
| Time per document | 25 min | 4 min | 84% reduction |
| Documents per hour | 2.4 | 15 | 6x increase |
| Error correction rate | 25% | 3% | 88% reduction |
| Monthly cost (labor) | ₹41,600 | ₹8,320 | 80% savings |

### User Satisfaction
- Ease of use rating: > 4.5/5
- Would recommend: > 90%
- Training time needed: < 15 minutes
- Support tickets: < 1 per 100 documents

---

## Project Completion Checklist

### Development
- [ ] Backend fully functional
- [ ] Frontend complete and styled
- [ ] Document extraction working
- [ ] Document generation working
- [ ] All routes tested
- [ ] Error handling implemented
- [ ] Code documented

### Testing
- [ ] Unit tests passing
- [ ] Integration tests passing
- [ ] UAT completed
- [ ] Edge cases handled
- [ ] Performance benchmarks met
- [ ] Security review done

### Documentation
- [ ] README created
- [ ] User guide written
- [ ] Technical docs complete
- [ ] API documented
- [ ] Deployment guide ready

### Deployment
- [ ] Localhost deployment working
- [ ] Production deployment successful
- [ ] SSL certificate configured
- [ ] Monitoring set up
- [ ] Backup strategy in place

### Handover
- [ ] User training completed
- [ ] Support process defined
- [ ] Maintenance plan documented
- [ ] Source code transferred
- [ ] Access credentials shared

---

## Future Enhancements (Post v1.0)

### Phase 2 Features
- User authentication
- Document history
- Batch processing
- Email notifications
- Template management

### Phase 3 Features
- Additional document types (Form B, etc.)
- API for third-party integration
- Mobile app
- Advanced analytics
- Workflow automation

### Phase 4 Features
- AI-powered extraction improvements
- Multi-language support
- Integration with document management systems
- Automated SEBI submission
- Compliance tracking

---

**End of PRD**

---

## Quick Reference

### File Locations
- Template: `docs/Annex_A_Template.docx`
- Sample: `docs/Sigma_Finstock_Sample.docx`
- Backend: `backend/`
- Frontend: `templates/` and `static/`

### Key Commands
```bash
# Install
pip install -r backend/requirements.txt

# Run
python backend/app.py

# Test
python test_extractor.py
python test_generator.py

# Deploy
vercel --prod
```

### Support Contacts
- Technical Issues: [email]
- User Questions: [email]
- Feature Requests: [email]
