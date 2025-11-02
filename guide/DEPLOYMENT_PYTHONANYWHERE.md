# Deployment Guide - PythonAnywhere

Complete guide to deploy the Annex A Generator on PythonAnywhere for free.

## 📋 Prerequisites

- GitHub account (to push your code)
- PythonAnywhere free account (sign up at pythonanywhere.com)

---

## 🚀 Step-by-Step Deployment

### Step 1: Prepare Your Code for Deployment

#### 1.1 Create a requirements.txt for production

Already done! Your `backend/requirements.txt` is ready.

#### 1.2 Push code to GitHub

```bash
cd /Users/anand/Documents/GitHub/AIF-Autogen

# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Annex A Generator"

# Add remote (replace with your GitHub repo URL)
git remote add origin https://github.com/yourusername/AIF-Autogen.git

# Push
git push -u origin main
```

---

### Step 2: Sign Up for PythonAnywhere

1. Go to https://www.pythonanywhere.com
2. Click "Pricing & signup"
3. Choose "Create a Beginner account" (FREE)
4. Complete registration
5. Verify your email

---

### Step 3: Clone Your Repository

1. **Open a Bash console** in PythonAnywhere
   - Dashboard → "New console" → "$ Bash"

2. **Clone your repository:**
   ```bash
   git clone https://github.com/yourusername/AIF-Autogen.git
   cd AIF-Autogen
   ```

3. **Verify files:**
   ```bash
   ls -la
   ```

---

### Step 4: Set Up Virtual Environment

```bash
# Create virtual environment
mkvirtualenv --python=/usr/bin/python3.10 annex-env

# Activate it (should auto-activate after creation)
workon annex-env

# Install dependencies
cd backend
pip install -r requirements.txt
```

---

### Step 5: Create WSGI Configuration File

1. Go to **Web** tab in PythonAnywhere dashboard
2. Click **"Add a new web app"**
3. Choose **"Manual configuration"**
4. Select **Python 3.10**
5. Click through to create the app

6. **Edit the WSGI configuration file:**
   - In the Web tab, find "Code" section
   - Click on the WSGI configuration file link
   - Replace ALL content with:

```python
import sys
import os

# Add your project directory to the sys.path
project_home = '/home/yourusername/AIF-Autogen'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Add backend directory
backend_path = os.path.join(project_home, 'backend')
if backend_path not in sys.path:
    sys.path.insert(0, backend_path)

# Set up paths for Flask to find templates and static files
os.chdir(project_home)

# Import Flask app
from backend.app import app as application
```

**Important:** Replace `yourusername` with your actual PythonAnywhere username!

---

### Step 6: Configure Static Files

In the **Web** tab, scroll to "Static files" section:

| URL | Directory |
|-----|-----------|
| `/static/` | `/home/yourusername/AIF-Autogen/static` |

Click "Add new static file mapping" and enter the above.

---

### Step 7: Configure Virtual Environment

In the **Web** tab, find "Virtualenv" section:

```
/home/yourusername/.virtualenvs/annex-env
```

Enter this path and click the checkmark.

---

### Step 8: Set Up Working Directories

Go back to Bash console:

```bash
cd /home/yourusername/AIF-Autogen

# Create necessary directories
mkdir -p uploads outputs

# Set permissions
chmod 755 uploads outputs
```

---

### Step 9: Update app.py for PythonAnywhere

The app needs to know it's running on PythonAnywhere. Edit `backend/app.py`:

**Change the paths to be absolute:**

```python
# Get the base directory (project root)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
app.config['UPLOAD_FOLDER'] = os.path.join(BASE_DIR, 'uploads')
app.config['OUTPUT_FOLDER'] = os.path.join(BASE_DIR, 'outputs')
app.config['TEMPLATE_PATH'] = os.path.join(BASE_DIR, 'docs', 'Annex A - Trustee Undertaking - Form A.docx')
```

This is already done in your current code, so you're good!

---

### Step 10: Reload Your Web App

1. Go to **Web** tab
2. Click the big green **"Reload"** button
3. Wait for reload to complete

---

### Step 11: Test Your Application

Your app should now be live at:
```
https://yourusername.pythonanywhere.com
```

Test the following:
- ✅ Page loads
- ✅ Can upload Form A
- ✅ Data extraction works
- ✅ Can generate Annex A
- ✅ Can download generated file

---

## 🔧 Troubleshooting

### Issue: "Import Error" or "Module not found"

**Solution:**
1. Check virtual environment is activated
2. Reinstall dependencies:
   ```bash
   workon annex-env
   cd /home/yourusername/AIF-Autogen/backend
   pip install -r requirements.txt
   ```
3. Reload web app

### Issue: "Template not found"

**Solution:**
1. Check template file exists:
   ```bash
   ls -la /home/yourusername/AIF-Autogen/docs/
   ```
2. Verify path in app.py is correct
3. Check file permissions

### Issue: "Permission denied" for uploads/outputs

**Solution:**
```bash
cd /home/yourusername/AIF-Autogen
chmod 755 uploads outputs
```

### Issue: Static files (CSS/JS) not loading

**Solution:**
1. Check static files mapping in Web tab
2. Verify path is correct: `/home/yourusername/AIF-Autogen/static`
3. Reload web app

### Issue: Application errors

**Solution:**
1. Check error logs:
   - Web tab → Log files → Error log
2. Check server log:
   - Web tab → Log files → Server log
3. Enable Flask debug mode temporarily (not recommended for production)

---

## 📊 Free Tier Limitations

| Resource | Limit | Impact |
|----------|-------|--------|
| Disk space | 512 MB | Should be enough for templates + generated docs |
| CPU time | 100 seconds/day | Enough for ~100-200 document generations |
| Web apps | 1 | One app (this project) |
| Always-on | ✅ Yes | No sleeping! |
| HTTPS | ✅ Yes | Secure by default |
| Custom domain | ❌ No | Use yourusername.pythonanywhere.com |

---

## 🔄 Updating Your Application

When you make changes to your code:

```bash
# In PythonAnywhere Bash console
cd /home/yourusername/AIF-Autogen
git pull origin main

# If dependencies changed
workon annex-env
cd backend
pip install -r requirements.txt

# Reload web app from Web tab
```

---

## 🎯 Best Practices

### 1. Clean Up Old Files

Create a cleanup script to delete old uploads/outputs:

```bash
# In Bash console, create a script
nano cleanup.sh
```

Add:
```bash
#!/bin/bash
find /home/yourusername/AIF-Autogen/uploads -type f -mtime +1 -delete
find /home/yourusername/AIF-Autogen/outputs -type f -mtime +7 -delete
```

Schedule it to run daily in the Tasks tab.

### 2. Monitor Usage

- Check CPU usage in Dashboard
- Monitor disk space
- Review error logs regularly

### 3. Backup Important Files

- Keep template file backed up
- Store generated documents externally if needed
- Regular git commits

---

## 🌟 Upgrade Options

If you need more resources:

| Plan | Price | Benefits |
|------|-------|----------|
| Hacker | $5/month | 1GB storage, more CPU, custom domain |
| Web Dev | $12/month | 3GB storage, even more CPU, multiple apps |

---

## 📞 Support

**PythonAnywhere Help:**
- Forum: https://www.pythonanywhere.com/forums/
- Help pages: https://help.pythonanywhere.com/
- Email: support@pythonanywhere.com

**Your Application Issues:**
- Check error logs first
- Review this guide
- Test locally before deploying

---

## ✅ Deployment Checklist

- [ ] Code pushed to GitHub
- [ ] PythonAnywhere account created
- [ ] Repository cloned
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] WSGI file configured
- [ ] Static files mapped
- [ ] Virtual environment path set
- [ ] Working directories created
- [ ] Web app reloaded
- [ ] Application tested
- [ ] Template file uploaded
- [ ] Sample Form A uploaded (for testing)

---

## 🎉 Success!

Once deployed, share this URL with your client:
```
https://yourusername.pythonanywhere.com
```

Your client can:
- ✅ Access anytime (always-on)
- ✅ Upload their Form A documents
- ✅ Generate Annex A documents
- ✅ Download generated files
- ✅ Test the full workflow

**Professional tip:** Create a custom subdomain like:
- `annexa.pythonanywhere.com` (if available)
- `aifautogen.pythonanywhere.com`

This looks more professional than using your personal username.

---

**Deployment Time:** ~30 minutes  
**Cost:** FREE forever  
**Maintenance:** Minimal (just git pull to update)

🚀 **You're ready to deploy!**

