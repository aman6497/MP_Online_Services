# ═══════════════════════════════════════════════════════════════
# PythonAnywhere Deployment Guide
# MP Online / Cyber Café Management System
# ═══════════════════════════════════════════════════════════════

## STEP 1: CREATE PYTHONANYWHERE ACCOUNT

1. Go to: https://www.pythonanywhere.com/
2. Click "Pricing & signup"
3. Choose "Create a Beginner account" (FREE)
4. Sign up with email
5. Verify your email

---

## STEP 2: UPLOAD YOUR CODE

### Option A: Using Git (Recommended)

1. In PythonAnywhere, go to "Consoles" → "Bash"
2. Run these commands:

```bash
git clone https://github.com/YOUR_USERNAME/MpOnline.git
cd MpOnline
```

### Option B: Manual Upload

1. Compress your MpOnline folder to .zip
2. Go to "Files" tab in PythonAnywhere
3. Upload the .zip file
4. In Bash console, unzip:

```bash
cd ~
unzip MpOnline.zip
cd MpOnline
```

---

## STEP 3: CREATE VIRTUAL ENVIRONMENT

In Bash console:

```bash
cd ~/MpOnline
python3.10 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## STEP 4: SET UP WEB APP

1. Go to "Web" tab
2. Click "Add a new web app"
3. Choose "Manual configuration"
4. Select "Python 3.10"
5. Click Next

---

## STEP 5: CONFIGURE WSGI FILE

1. In "Web" tab, find "Code" section
2. Click on WSGI configuration file link
3. DELETE all existing content
4. Paste this:

```python
import sys
import os

# Add your project directory to the sys.path
project_home = '/home/YOUR_USERNAME/MpOnline'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Set environment variable
os.environ['PYTHONANYWHERE_SITE'] = '1'

# Import Flask app
from app import app as application

# Initialize database
with application.app_context():
    from app import init_db
    init_db()
```

5. Replace YOUR_USERNAME with your actual PythonAnywhere username
6. Save the file (Ctrl+S or click Save)

---

## STEP 6: SET VIRTUAL ENVIRONMENT PATH

1. In "Web" tab, find "Virtualenv" section
2. Enter path: `/home/YOUR_USERNAME/MpOnline/venv`
3. Replace YOUR_USERNAME with your username

---

## STEP 7: SET STATIC FILES

1. In "Web" tab, scroll to "Static files" section
2. Add these mappings:

URL: `/static/`
Directory: `/home/YOUR_USERNAME/MpOnline/static/`

---

## STEP 8: RELOAD WEB APP

1. Scroll to top of "Web" tab
2. Click the big green "Reload" button
3. Wait for reload to complete

---

## STEP 9: ACCESS YOUR APP

Your app is now live at:
```
https://YOUR_USERNAME.pythonanywhere.com
```

Share this URL with your staff!

---

## IMPORTANT NOTES

⚠️ **Security Warning:**
- No authentication = Anyone with URL can access
- Don't share URL publicly
- Only give to trusted staff members
- Consider adding authentication later

📌 **Free Tier Limits:**
- One web app only
- 512MB disk space
- Daily CPU quota
- App sleeps after inactivity (wakes on request)

💾 **Database & Files:**
- SQLite database persists
- Uploaded files persist
- Both stored in your account

---

## TROUBLESHOOTING

### Error: "ImportError" or "ModuleNotFoundError"
```bash
cd ~/MpOnline
source venv/bin/activate
pip install -r requirements.txt
```
Then reload web app

### Error: Database locked
- Free tier has limitations
- Try reloading the app
- Or restart from Bash console

### Photos/files not uploading
Check permissions in Bash:
```bash
cd ~/MpOnline
chmod -R 755 static/uploads/
```

### App shows error page
Check error log in "Web" tab → "Log files" → error.log

---

## UPDATING YOUR APP LATER

When you make changes:

```bash
cd ~/MpOnline
# Pull new code (if using git)
git pull

# Or re-upload files manually

# Reload web app from "Web" tab
```

---

## BACKUP YOUR DATA

Regular backups:

```bash
cd ~/MpOnline
# Download database.db from Files tab
# Download static/uploads/ folder
```

---

## UPGRADING TO PAID ($5/MONTH)

Benefits:
- More CPU time
- Custom domain support
- Better performance
- No sleep mode

Not necessary unless you hit free tier limits.

---

**That's it! Your app is now accessible from anywhere on the internet!** 🚀

Access it at: https://YOUR_USERNAME.pythonanywhere.com
