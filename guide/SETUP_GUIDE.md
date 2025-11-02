# Setup Guide - Annex A Generator

Complete step-by-step guide to set up and run the Annex A Generator on localhost.

## 📋 Prerequisites

Before you begin, ensure you have:

- **Python 3.9 or higher** installed
  - Check version: `python --version` or `python3 --version`
  - Download from: https://www.python.org/downloads/

- **pip** (Python package manager)
  - Usually comes with Python
  - Check: `pip --version` or `pip3 --version`

- **Microsoft Word** or compatible software
  - To view and verify generated documents

## 🚀 Step-by-Step Setup

### Step 1: Navigate to Project Directory

```bash
cd /Users/anand/Documents/GitHub/AIF-Autogen
```

### Step 2: Install Python Dependencies

```bash
cd backend
pip install -r requirements.txt
```

Or if you're using `pip3`:

```bash
pip3 install -r requirements.txt
```

**Expected output:**
```
Successfully installed flask-3.0.0 python-docx-1.1.0 werkzeug-3.0.1
```

### Step 3: Verify Installation

Test that dependencies are installed correctly:

```bash
python -c "import flask; import docx; print('✓ Dependencies installed successfully')"
```

Or with `python3`:

```bash
python3 -c "import flask; import docx; print('✓ Dependencies installed successfully')"
```

### Step 4: Verify Template Files

Ensure these files exist:

```bash
ls -la ../docs/
```

You should see:
- `Annex A - Trustee Undertaking - Form A.docx` (Template)
- `Sigma Finstock Trust_Draft Form A_v4_17.01.25.docx` (Sample)

## 🧪 Testing Phase

### Test 1: Document Extractor

Test data extraction from Form A:

```bash
cd ..  # Go back to project root
python test_extractor.py
```

**Expected output:**
```
Testing Document Extractor
✓ Trust Name         : Sigma Finstock Trust
✓ Trustee Company    : Orbis Trusteeship Services Private Limited
✓ Trustee Address    : [Full address]
✓ Contact Person     : [Name]
✓ Phone Number       : [Phone]
✓ Email              : [Email]

Summary: 6/6 fields extracted successfully
✅ TEST PASSED
```

### Test 2: Document Generator

Test document generation:

```bash
python test_generator.py
```

**Expected output:**
```
Testing Document Generator
✓ Document generated successfully

Output file    : outputs/Annex_A_20250102_XXXXXX.docx
File size      : XX,XXX bytes
✅ TEST PASSED
```

**Important:** Open the generated document in Microsoft Word to verify:
- All `[]` placeholders are replaced
- Formatting is preserved
- Data is correct

## 🎯 Running the Application

### Start the Flask Server

From the project root:

```bash
cd backend
python app.py
```

Or with `python3`:

```bash
python3 app.py
```

**Expected output:**
```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

### Access the Application

Open your web browser and navigate to:

```
http://localhost:5000
```

You should see the Annex A Generator interface.

## 📝 Using the Application

### Step 1: Upload Form A

1. Click "Choose File" button
2. Select a Form A document (.docx format)
3. Click "Upload and Extract Data"
4. Wait 10-15 seconds for extraction

### Step 2: Verify Extracted Data

- Review the extracted information
- All fields should be populated
- If any field shows "Not found", you can manually enter it later

### Step 3: Complete Additional Details

Fill in the required fields:
- **Place**: e.g., Mumbai, Delhi, Bangalore
- **Date**: Select from date picker (defaults to today)
- **Signatory Name**: Name of authorized person
- **Designation**: e.g., Authorized Signatory, Director
- **Contact Number**: Pre-filled, can override
- **Email**: Pre-filled, can override

### Step 4: Generate Document

1. Click "Generate Annex A Document"
2. Wait 5 seconds for generation
3. Document will be ready for download

### Step 5: Download and Verify

1. Click "Download Annex A"
2. Open in Microsoft Word
3. Verify all information is correct
4. Check formatting is preserved
5. Ready for SEBI submission!

## 🔧 Troubleshooting

### Issue: "Command not found: python"

**Solution:** Use `python3` instead:
```bash
python3 app.py
```

### Issue: "ModuleNotFoundError: No module named 'flask'"

**Solution:** Install dependencies:
```bash
pip install -r backend/requirements.txt
```

Or with pip3:
```bash
pip3 install -r backend/requirements.txt
```

### Issue: "Port 5000 already in use"

**Solution 1:** Stop the conflicting service
```bash
# On Mac/Linux
lsof -ti:5000 | xargs kill -9

# On Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**Solution 2:** Change the port in `backend/app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Use 5001 instead
```

### Issue: "Template not found"

**Solution:** Verify template path in `backend/app.py`:
```python
app.config['TEMPLATE_PATH'] = os.path.join(
    os.path.dirname(os.path.dirname(__file__)), 
    'docs', 
    'Annex A - Trustee Undertaking - Form A.docx'
)
```

### Issue: Data extraction returns "Not found" for all fields

**Possible causes:**
1. Form A document structure is different
2. Field labels don't match expected values

**Solution:** 
- Check the Form A document has tables
- Verify field labels match those in `document_extractor.py`
- You can manually enter missing data in the form

### Issue: Generated document has `[]` placeholders remaining

**Possible causes:**
1. Template doesn't use the expected placeholder format
2. Placeholder text doesn't match exactly

**Solution:**
- Verify template uses format: `Place: []`, `Date: []`, etc.
- Check `document_generator.py` for placeholder mappings

## 📊 Performance Expectations

- **Upload**: < 5 seconds
- **Extraction**: 10-15 seconds
- **Generation**: < 5 seconds
- **Total workflow**: 3-5 minutes (including user input)

## 🛑 Stopping the Server

To stop the Flask server:
- Press `Ctrl + C` in the terminal

## 📁 File Locations

After running the application:

- **Uploaded files**: `uploads/` folder
- **Generated documents**: `outputs/` folder
- **Logs**: Terminal/console output

## 🔒 Security Notes

- Application runs on localhost only (not accessible from other computers)
- Uploaded files are stored temporarily
- No data is sent to external servers
- All processing happens locally

## 📞 Getting Help

If you encounter issues:

1. Check the terminal/console for error messages
2. Review this troubleshooting section
3. Check the logs in the terminal where Flask is running
4. Verify all prerequisites are installed
5. Try running the test scripts again

## ✅ Success Checklist

Before considering setup complete:

- [ ] Python 3.9+ installed
- [ ] Dependencies installed successfully
- [ ] Template files in `docs/` folder
- [ ] Test extractor passes
- [ ] Test generator passes
- [ ] Flask server starts without errors
- [ ] Web interface loads in browser
- [ ] Can upload Form A document
- [ ] Data extraction works
- [ ] Document generation works
- [ ] Can download generated document
- [ ] Generated document opens in Word
- [ ] All placeholders replaced correctly
- [ ] Formatting preserved

## 🎉 Next Steps

Once setup is complete:

1. Test with your own Form A documents
2. Verify extraction accuracy
3. Adjust field mappings if needed
4. Customize template if required
5. Process real documents!

---

**Need help?** Check the main README.md or review the COMPLETE_PRD.md for detailed specifications.

