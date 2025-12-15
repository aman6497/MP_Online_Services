"""
INSTALLATION & SETUP INSTRUCTIONS
MP Online / Cyber Café Management System
"""

# ═══════════════════════════════════════════════════════════════
# STEP 1: VERIFY PYTHON INSTALLATION
# ═══════════════════════════════════════════════════════════════

# Open PowerShell and run:
python --version

# You should see: Python 3.8 or higher
# If not installed, download from: https://www.python.org/


# ═══════════════════════════════════════════════════════════════
# STEP 2: INSTALL DEPENDENCIES
# ═══════════════════════════════════════════════════════════════

# In PowerShell, navigate to project folder:
cd C:\Users\Lenovo\MpOnline

# Install Flask and dependencies:
pip install -r requirements.txt

# Or install manually:
pip install Flask Werkzeug


# ═══════════════════════════════════════════════════════════════
# STEP 3: RUN THE APPLICATION
# ═══════════════════════════════════════════════════════════════

# Option A: Using batch file (easiest)
# Just double-click: start.bat

# Option B: Using PowerShell
python app.py


# ═══════════════════════════════════════════════════════════════
# STEP 4: ACCESS THE APPLICATION
# ═══════════════════════════════════════════════════════════════

# Local access:
http://localhost:5000

# From other devices (find your IP first):
ipconfig
# Look for IPv4 Address (e.g., 192.168.1.100)
# Then access from other devices:
http://192.168.1.100:5000


# ═══════════════════════════════════════════════════════════════
# COMPLETE PROJECT FILES
# ═══════════════════════════════════════════════════════════════

"""
MpOnline/
│
├── app.py                          ✓ Flask application
├── database.db                     ✓ Auto-created on first run
├── requirements.txt                ✓ Dependencies
├── start.bat                       ✓ Easy startup script
├── README.md                       ✓ Full documentation
├── QUICK_START.txt                 ✓ Quick reference
├── .gitignore                      ✓ Git ignore rules
│
├── templates/
│   ├── dashboard.html              ✓ Main page
│   ├── customer_detail.html        ✓ Customer details
│   └── add_customer.html           ✓ Add customer form
│
└── static/
    ├── css/
    │   └── style.css               ✓ Custom styles
    ├── js/
    │   └── app.js                  ✓ JavaScript
    └── uploads/
        └── customers/              ✓ File storage
"""


# ═══════════════════════════════════════════════════════════════
# FEATURES IMPLEMENTED
# ═══════════════════════════════════════════════════════════════

"""
✓ Customer Management
  - Add customers with photo
  - View customer details
  - Search by name/mobile
  
✓ Dashboard
  - Card-based layout
  - Sort (Name, Date)
  - Group (Work Type, Status)
  - Real-time search
  
✓ Work Management
  - Multiple works per customer
  - Status tracking (Pending/Submitted/Completed)
  - Staff assignment
  - Update status
  
✓ Document Management
  - Upload PDF, JPG, PNG
  - View in browser
  - Download
  - WhatsApp sharing
  - Delete documents
  
✓ Database
  - SQLite (auto-created)
  - 3 tables (customer, work, document)
  - Foreign key relationships
  
✓ UI/UX
  - Bootstrap 5
  - Responsive design
  - Color-coded status
  - Gradient header
  - Hover effects
  - Icons throughout
  
✓ Additional Features
  - File validation
  - Size limit (16MB)
  - Auto-focus on modals
  - Form validation
  - Keyboard shortcuts
  - Loading spinners
"""


# ═══════════════════════════════════════════════════════════════
# TESTING CHECKLIST
# ═══════════════════════════════════════════════════════════════

"""
After starting the application, test:

□ Add customer without photo
□ Add customer with photo
□ Search customer by name
□ Search customer by mobile
□ Sort by name (A-Z, Z-A)
□ Sort by date (newest, oldest)
□ Group by work type
□ Group by status
□ Click customer card to view details
□ Add work to customer
□ Update work status
□ Upload document (PDF)
□ Upload document (JPG/PNG)
□ View document in browser
□ Download document
□ Share document on WhatsApp
□ Delete document
"""


# ═══════════════════════════════════════════════════════════════
# COMMON COMMANDS
# ═══════════════════════════════════════════════════════════════

# Start server
python app.py

# Install dependencies
pip install -r requirements.txt

# Check Python version
python --version

# Check installed packages
pip list

# Find your IP address
ipconfig

# Stop server
# Press Ctrl+C in the terminal


# ═══════════════════════════════════════════════════════════════
# PRODUCTION TIPS
# ═══════════════════════════════════════════════════════════════

"""
For production deployment:

1. Disable debug mode in app.py:
   app.run(debug=False, host='0.0.0.0', port=5000)

2. Use a production WSGI server:
   pip install waitress
   # Then in app.py replace last line with:
   from waitress import serve
   serve(app, host='0.0.0.0', port=5000)

3. Set up regular database backups

4. Configure firewall if needed

5. Consider adding basic auth if needed
"""


# ═══════════════════════════════════════════════════════════════
# BACKUP PROCEDURE
# ═══════════════════════════════════════════════════════════════

"""
To backup your data:

1. Copy these files/folders:
   - database.db
   - static/uploads/customers/

2. Restore by copying them back to the same location

3. Schedule regular backups (daily/weekly)
"""

print("Setup instructions complete!")
print("Run: python app.py")
