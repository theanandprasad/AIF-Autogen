# 🚀 Quick Deployment Checklist

Fast-track guide to deploy your Annex A Generator for client demo.

---

## ⏱️ **Time Required: 30 minutes**

---

## ✅ **Pre-Deployment Checklist**

### Local Testing
- [x] Application runs on localhost ✅
- [x] Document extraction works ✅
- [x] Document generation works ✅
- [x] All tests pass ✅

### Code Preparation
- [ ] Push code to GitHub
- [ ] Verify all files are committed
- [ ] Ensure `.gitignore` is working
- [ ] Template files are in `docs/` folder

---

## 🏆 **Recommended: PythonAnywhere Deployment**

### Step 1: GitHub Setup (5 minutes)
```bash
cd /Users/anand/Documents/GitHub/AIF-Autogen

# Check git status
git status

# Add all files
git add .

# Commit
git commit -m "Ready for deployment"

# Create GitHub repo and push
# (Follow GitHub instructions to create repo)
git remote add origin https://github.com/YOUR_USERNAME/AIF-Autogen.git
git push -u origin main
```

- [ ] Code pushed to GitHub
- [ ] Repository is public or accessible

---

### Step 2: PythonAnywhere Account (3 minutes)
1. Go to https://www.pythonanywhere.com
2. Click "Pricing & signup"
3. Choose "Create a Beginner account" (FREE)
4. Complete registration
5. Verify email

- [ ] Account created
- [ ] Email verified
- [ ] Logged in to dashboard

---

### Step 3: Clone Repository (2 minutes)
In PythonAnywhere:
1. Open "Consoles" tab
2. Start a new "Bash" console
3. Run:
```bash
git clone https://github.com/YOUR_USERNAME/AIF-Autogen.git
cd AIF-Autogen
ls -la
```

- [ ] Repository cloned
- [ ] All files present

---

### Step 4: Virtual Environment (5 minutes)
```bash
# Create virtual environment
mkvirtualenv --python=/usr/bin/python3.10 annex-env

# Should auto-activate, if not:
workon annex-env

# Install dependencies
cd backend
pip install -r requirements.txt
```

- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] No errors in installation

---

### Step 5: Web App Configuration (10 minutes)

#### 5.1 Create Web App
1. Go to "Web" tab
2. Click "Add a new web app"
3. Choose "Manual configuration"
4. Select "Python 3.10"
5. Click through to create

- [ ] Web app created

#### 5.2 Configure WSGI File
1. In Web tab, find "Code" section
2. Click WSGI configuration file link
3. Replace ALL content with:

```python
import sys
import os

# IMPORTANT: Replace 'yourusername' with your actual PythonAnywhere username!
project_home = '/home/yourusername/AIF-Autogen'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

backend_path = os.path.join(project_home, 'backend')
if backend_path not in sys.path:
    sys.path.insert(0, backend_path)

os.chdir(project_home)

from backend.app import app as application
```

4. Save (Ctrl+S or click Save button)

- [ ] WSGI file configured
- [ ] Username replaced correctly

#### 5.3 Configure Static Files
In Web tab, "Static files" section:
1. Click "Enter URL" → `/static/`
2. Click "Enter path" → `/home/yourusername/AIF-Autogen/static`
3. Click checkmark to save

- [ ] Static files mapped

#### 5.4 Configure Virtual Environment
In Web tab, "Virtualenv" section:
1. Enter: `/home/yourusername/.virtualenvs/annex-env`
2. Click checkmark

- [ ] Virtual environment path set

---

### Step 6: Create Working Directories (2 minutes)
Back in Bash console:
```bash
cd /home/yourusername/AIF-Autogen
mkdir -p uploads outputs
chmod 755 uploads outputs
```

- [ ] Directories created
- [ ] Permissions set

---

### Step 7: Reload Web App (1 minute)
1. Go to Web tab
2. Click big green "Reload" button
3. Wait for "Reloaded successfully" message

- [ ] Web app reloaded

---

### Step 8: Test Your Application (2 minutes)

Your app is now live at: `https://yourusername.pythonanywhere.com`

Test checklist:
- [ ] Page loads without errors
- [ ] CSS styling appears correctly
- [ ] Upload button visible
- [ ] Can upload Form A document
- [ ] Data extraction works
- [ ] Can fill in form fields
- [ ] Can generate Annex A
- [ ] Can download generated file

---

## 🎉 **Deployment Complete!**

### Your Live URL:
```
https://yourusername.pythonanywhere.com
```

### Share with Client:
```
Hi [Client Name],

The Annex A Generator demo is now live!

🔗 Access here: https://yourusername.pythonanywhere.com

You can:
✅ Upload Form A documents
✅ Automatically extract trust and trustee information
✅ Generate compliant Annex A documents
✅ Download ready-to-submit documents

The system is available 24/7 for your testing.

Please let me know if you have any questions!

Best regards,
[Your Name]
```

---

## 🔧 **Troubleshooting Quick Fixes**

### Issue: Page shows "Something went wrong"
**Fix:**
1. Check error log: Web tab → Log files → Error log
2. Common issue: WSGI file username not updated
3. Fix and reload web app

### Issue: Static files (CSS) not loading
**Fix:**
1. Verify static files path in Web tab
2. Should be: `/home/yourusername/AIF-Autogen/static`
3. Reload web app

### Issue: Import errors
**Fix:**
```bash
workon annex-env
cd /home/yourusername/AIF-Autogen/backend
pip install -r requirements.txt --force-reinstall
```
Then reload web app

### Issue: Template not found
**Fix:**
```bash
cd /home/yourusername/AIF-Autogen
ls -la docs/
# Verify template file exists
```

---

## 📊 **Post-Deployment Monitoring**

### Daily Checks (First Week)
- [ ] Check error logs
- [ ] Monitor CPU usage (Dashboard)
- [ ] Check disk space usage
- [ ] Test application functionality

### Weekly Maintenance
- [ ] Review usage statistics
- [ ] Clean up old files (uploads/outputs)
- [ ] Update code if needed (git pull)

---

## 🔄 **Updating Your Deployed App**

When you make changes:

```bash
# On your local machine
git add .
git commit -m "Update description"
git push

# On PythonAnywhere Bash console
cd /home/yourusername/AIF-Autogen
git pull origin main

# If dependencies changed
workon annex-env
cd backend
pip install -r requirements.txt

# Reload web app from Web tab
```

---

## 💰 **Cost Tracking**

### Free Tier Limits
- ✅ 512 MB disk space
- ✅ 100 CPU seconds/day
- ✅ 1 web app
- ✅ Always-on (no sleeping)

### When to Upgrade ($5/month)
- ⚠️ Need custom domain
- ⚠️ Need more disk space (> 512MB)
- ⚠️ Need more CPU time (> 100s/day)
- ⚠️ Need multiple web apps

---

## 📞 **Support Contacts**

### PythonAnywhere Support
- Forum: https://www.pythonanywhere.com/forums/
- Help: https://help.pythonanywhere.com/
- Email: support@pythonanywhere.com

### Your Application Issues
- Check error logs first
- Review DEPLOYMENT_PYTHONANYWHERE.md
- Test locally to reproduce issue

---

## ✅ **Final Checklist Before Client Demo**

- [ ] Application deployed and accessible
- [ ] Tested full workflow (upload → extract → generate → download)
- [ ] Template file uploaded and working
- [ ] Sample Form A tested successfully
- [ ] Error handling tested (wrong file type, missing fields)
- [ ] Generated document verified in Microsoft Word
- [ ] URL shared with client
- [ ] Demo instructions prepared
- [ ] Backup plan ready (localhost if needed)

---

## 🎯 **Success Criteria**

Your deployment is successful when:
- ✅ Client can access URL anytime
- ✅ Upload works without errors
- ✅ Extraction shows correct data
- ✅ Generation completes in < 10 seconds
- ✅ Download works
- ✅ Generated document is properly formatted
- ✅ System is stable and responsive

---

## 🚀 **You're Ready!**

**Deployment Status:** ✅ COMPLETE

**Live URL:** https://yourusername.pythonanywhere.com

**Next Step:** Share with client and gather feedback!

---

**Questions?** Check `HOSTING_COMPARISON.md` for alternative options or `DEPLOYMENT_PYTHONANYWHERE.md` for detailed instructions.

