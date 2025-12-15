# Sahu Mp Online Services

**Internal Staff Tool for Customer Management**

---

## 📋 Overview

This is a complete web-based internal management system for MP Online / Cyber Café operations. It helps staff manage customers, track work orders, and handle document uploads efficiently.

**Key Features:**
- ✅ Customer database management
- ✅ Work order tracking with status updates
- ✅ Document upload & management
- ✅ WhatsApp document sharing
- ✅ Search, sort, and group functionality
- ✅ No authentication (internal use only)

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Open PowerShell in the project folder**
   ```powershell
   cd C:\Users\Lenovo\MpOnline
   ```

2. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```powershell
   python app.py
   ```

4. **Access the application**
   - Open your browser and go to: **http://localhost:5000**
   - Or from other devices on the same network: **http://YOUR_PC_IP:5000**

---

## 📁 Project Structure

```
MpOnline/
│
├── app.py                          # Flask backend (main application)
├── database.db                     # SQLite database (auto-created)
├── requirements.txt                # Python dependencies
│
├── templates/                      # HTML templates
│   ├── dashboard.html              # Main dashboard with customer cards
│   ├── customer_detail.html        # Customer details, work & documents
│   └── add_customer.html           # Add new customer form
│
├── static/                         # Static files
│   ├── css/
│   │   └── style.css               # Custom styling
│   ├── js/
│   │   └── app.js                  # JavaScript functionality
│   └── uploads/
│       └── customers/              # Customer photos & documents
│           └── <customer_id>/      # Individual customer folders
│
└── README.md                       # This file
```

---

## 🎯 Features in Detail

### 1. Dashboard
- View all customers in card format
- Search by name or mobile number
- Sort by: Name (A-Z, Z-A), Date (Newest, Oldest)
- Group by: Work Type, Status
- Click any card to view customer details

### 2. Customer Management
- Add new customers with name, mobile, and photo
- View customer information
- Track multiple works per customer
- Upload and manage documents

### 3. Work Management
- Add multiple work entries per customer
- Work types: MP Online, PAN Card, Aadhar, Certificate, Passport, etc.
- Status tracking: Pending → Submitted → Completed
- Staff name assignment
- Update status anytime

### 4. Document Management
- Upload documents (PDF, JPG, PNG)
- Document types: Aadhar, PAN, Voter ID, Forms, Photos, etc.
- View documents in browser
- Download documents
- **Share via WhatsApp** (generates shareable link)
- Delete documents when needed

---

## 💾 Database Schema

### CUSTOMER Table
| Column       | Type    | Description                |
|--------------|---------|----------------------------|
| id           | INTEGER | Primary key (auto)         |
| name         | TEXT    | Customer name              |
| mobile       | TEXT    | Mobile number (10 digits)  |
| photo        | TEXT    | Photo file path            |
| created_date | TEXT    | Registration timestamp     |

### WORK Table
| Column       | Type    | Description                |
|--------------|---------|----------------------------|
| id           | INTEGER | Primary key (auto)         |
| customer_id  | INTEGER | Foreign key → customer.id  |
| work_type    | TEXT    | Type of work               |
| status       | TEXT    | Pending/Submitted/Completed|
| staff_name   | TEXT    | Staff handling the work    |
| date         | TEXT    | Work date timestamp        |

### DOCUMENT Table
| Column        | Type    | Description                |
|---------------|---------|----------------------------|
| id            | INTEGER | Primary key (auto)         |
| customer_id   | INTEGER | Foreign key → customer.id  |
| doc_name      | TEXT    | Document type/name         |
| file_path     | TEXT    | File storage path          |
| uploaded_date | TEXT    | Upload timestamp           |

---

## 🔧 Configuration

### File Upload Settings
- **Allowed formats:** PDF, JPG, JPEG, PNG
- **Max file size:** 16MB
- **Storage location:** `static/uploads/customers/<customer_id>/`

### Server Settings
- **Host:** 0.0.0.0 (accessible from network)
- **Port:** 5000
- **Debug Mode:** Enabled (disable in production)

---

## 📱 WhatsApp Integration

Documents can be shared via WhatsApp with a single click:
1. Click "Share on WhatsApp" button
2. System generates a download link
3. Opens WhatsApp with pre-filled message
4. Send to any contact or group

---

## 🎨 UI Features

- **Responsive Design:** Works on desktop, tablet, and mobile
- **Bootstrap 5:** Modern, clean interface
- **Color-coded Status:**
  - 🔴 Red = Pending
  - 🟡 Yellow = Submitted
  - 🟢 Green = Completed
- **Gradient Header:** Eye-catching purple gradient
- **Hover Effects:** Cards lift on hover
- **Icons:** Bootstrap Icons throughout

---

## ⚡ Keyboard Shortcuts

- **Ctrl/Cmd + K:** Focus search box
- **Escape:** Clear search (when focused)

---

## 🔒 Security Notes

⚠️ **IMPORTANT:** This application has NO authentication and is designed for internal use only.

**Recommendations:**
- Run only on trusted local network
- Do not expose to public internet
- Consider firewall rules if needed
- Regular database backups recommended

---

## 🐛 Troubleshooting

### Application won't start
```powershell
# Check if Flask is installed
pip list | Select-String Flask

# Reinstall dependencies
pip install -r requirements.txt
```

### Database errors
```powershell
# Delete database and restart (will lose data!)
Remove-Item database.db
python app.py
```

### Port already in use
```powershell
# Find process using port 5000
Get-Process -Id (Get-NetTCPConnection -LocalPort 5000).OwningProcess

# Change port in app.py (last line)
app.run(debug=True, host='0.0.0.0', port=5001)
```

### File upload fails
- Check file size (max 16MB)
- Verify file format (PDF, JPG, PNG only)
- Ensure uploads folder has write permissions

---

## 📊 Usage Statistics

The database stores:
- Customer count
- Work count per customer
- Document count per customer
- Status distribution

You can query these using SQLite browser or add analytics to the dashboard.

---

## 🛠️ Future Enhancements (Optional)

- [ ] Print customer receipts
- [ ] Export customer data to Excel
- [ ] SMS notifications
- [ ] Payment tracking
- [ ] Daily work reports
- [ ] Multi-user support with roles
- [ ] Backup/restore functionality

---

## 📞 Support

For issues or customization requests, contact your system administrator.

---

## 📄 License

Internal use only - All rights reserved to MP Online & Cyber Café

---

## ✨ Credits

**Developed by:** Senior Full-Stack Engineer  
**Technology:** Python Flask + SQLite + Bootstrap 5  
**Version:** 1.0  
**Date:** December 2025

---

**🎉 Enjoy managing your cyber café efficiently!**
