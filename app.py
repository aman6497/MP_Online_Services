"""
MP Online / Cyber Café Management System
Internal staff tool for managing customers, work, and documents
"""

from flask import Flask, render_template, request, redirect, url_for, send_file, jsonify
import sqlite3
import os
from datetime import datetime
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads/customers'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
ALLOWED_EXTENSIONS = {'pdf', 'jpg', 'jpeg', 'png'}

# ─────────────────────────────────────────────────────────
# DATABASE INITIALIZATION
# ─────────────────────────────────────────────────────────

def init_db():
    """Initialize SQLite database with required tables"""
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Create CUSTOMER table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customer (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            mobile TEXT NOT NULL,
            photo TEXT,
            created_date TEXT NOT NULL
        )
    ''')
    
    # Create WORK table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS work (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            work_type TEXT NOT NULL,
            status TEXT NOT NULL,
            staff_name TEXT,
            date TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customer(id)
        )
    ''')
    
    # Create DOCUMENT table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS document (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            doc_name TEXT NOT NULL,
            file_path TEXT NOT NULL,
            uploaded_date TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customer(id)
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✓ Database initialized successfully")

def get_db_connection():
    """Create database connection with row factory"""
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ─────────────────────────────────────────────────────────
# DASHBOARD ROUTE
# ─────────────────────────────────────────────────────────

@app.route('/')
def dashboard():
    """Main dashboard with sorting, grouping, and search"""
    conn = get_db_connection()
    
    # Get query parameters
    sort_by = request.args.get('sort', 'newest')
    group_by = request.args.get('group', 'none')
    search_query = request.args.get('search', '').strip()
    
    # Base query to get customers with their latest work
    query = '''
        SELECT 
            c.id,
            c.name,
            c.mobile,
            c.photo,
            c.created_date,
            w.work_type,
            w.status,
            w.date as work_date
        FROM customer c
        LEFT JOIN (
            SELECT customer_id, work_type, status, date,
                   ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY date DESC) as rn
            FROM work
        ) w ON c.id = w.customer_id AND w.rn = 1
    '''
    
    # Add search filter
    params = []
    if search_query:
        query += ' WHERE c.name LIKE ? OR c.mobile LIKE ?'
        search_param = f'%{search_query}%'
        params = [search_param, search_param]
    
    # Add sorting
    if sort_by == 'name_asc':
        query += ' ORDER BY c.name ASC'
    elif sort_by == 'name_desc':
        query += ' ORDER BY c.name DESC'
    elif sort_by == 'oldest':
        query += ' ORDER BY c.created_date ASC'
    else:  # newest (default)
        query += ' ORDER BY c.created_date DESC'
    
    customers = conn.execute(query, params).fetchall()
    conn.close()
    
    # Group customers if requested
    grouped_customers = {}
    if group_by == 'work_type':
        for customer in customers:
            work_type = customer['work_type'] or 'No Work Assigned'
            if work_type not in grouped_customers:
                grouped_customers[work_type] = []
            grouped_customers[work_type].append(customer)
    elif group_by == 'status':
        for customer in customers:
            status = customer['status'] or 'No Status'
            if status not in grouped_customers:
                grouped_customers[status] = []
            grouped_customers[status].append(customer)
    else:
        grouped_customers = {'All Customers': customers}
    
    return render_template('dashboard.html', 
                         grouped_customers=grouped_customers,
                         sort_by=sort_by,
                         group_by=group_by,
                         search_query=search_query)

# ─────────────────────────────────────────────────────────
# ADD CUSTOMER ROUTES
# ─────────────────────────────────────────────────────────

@app.route('/add_customer', methods=['GET', 'POST'])
def add_customer():
    """Add new customer"""
    if request.method == 'POST':
        name = request.form['name']
        mobile = request.form['mobile']
        photo_path = None
        
        # Handle photo upload
        if 'photo' in request.files:
            photo = request.files['photo']
            if photo and photo.filename and allowed_file(photo.filename):
                # Create temporary customer folder
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                temp_filename = secure_filename(f"{timestamp}_{photo.filename}")
                temp_path = os.path.join(app.config['UPLOAD_FOLDER'], 'temp')
                os.makedirs(temp_path, exist_ok=True)
                photo_path = os.path.join('temp', temp_filename)
                photo.save(os.path.join(app.config['UPLOAD_FOLDER'], photo_path))
        
        # Insert customer
        conn = get_db_connection()
        created_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor = conn.execute(
            'INSERT INTO customer (name, mobile, photo, created_date) VALUES (?, ?, ?, ?)',
            (name, mobile, photo_path, created_date)
        )
        customer_id = cursor.lastrowid
        conn.commit()
        
        # Move photo to customer-specific folder if exists
        if photo_path:
            customer_folder = os.path.join(app.config['UPLOAD_FOLDER'], str(customer_id))
            os.makedirs(customer_folder, exist_ok=True)
            
            old_path = os.path.join(app.config['UPLOAD_FOLDER'], photo_path)
            new_filename = secure_filename(photo.filename)
            new_path = os.path.join(customer_folder, new_filename)
            
            os.rename(old_path, new_path)
            
            # Update database with new path (use forward slashes)
            relative_path = f"{customer_id}/{new_filename}"
            conn.execute('UPDATE customer SET photo = ? WHERE id = ?', (relative_path, customer_id))
            conn.commit()
        
        conn.close()
        return redirect(url_for('customer_detail', customer_id=customer_id))
    
    return render_template('add_customer.html')

# ─────────────────────────────────────────────────────────
# CUSTOMER DETAIL ROUTES
# ─────────────────────────────────────────────────────────

@app.route('/customer/<int:customer_id>')
def customer_detail(customer_id):
    """View customer details with works and documents"""
    conn = get_db_connection()
    
    # Get customer info
    customer = conn.execute('SELECT * FROM customer WHERE id = ?', (customer_id,)).fetchone()
    
    if not customer:
        conn.close()
        return "Customer not found", 404
    
    # Get all works for this customer
    works = conn.execute(
        'SELECT * FROM work WHERE customer_id = ? ORDER BY date DESC',
        (customer_id,)
    ).fetchall()
    
    # Get all documents for this customer
    documents = conn.execute(
        'SELECT * FROM document WHERE customer_id = ? ORDER BY uploaded_date DESC',
        (customer_id,)
    ).fetchall()
    
    conn.close()
    
    return render_template('customer_detail.html',
                         customer=customer,
                         works=works,
                         documents=documents)

# ─────────────────────────────────────────────────────────
# WORK MANAGEMENT ROUTES
# ─────────────────────────────────────────────────────────

@app.route('/add_work/<int:customer_id>', methods=['POST'])
def add_work(customer_id):
    """Add new work for a customer"""
    work_type = request.form['work_type']
    
    # If "Other" is selected, use custom work type
    if work_type == 'Other':
        custom_work_type = request.form.get('custom_work_type', '').strip()
        if custom_work_type:
            work_type = custom_work_type
    
    status = request.form['status']
    staff_name = request.form.get('staff_name', '')
    date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    conn = get_db_connection()
    conn.execute(
        'INSERT INTO work (customer_id, work_type, status, staff_name, date) VALUES (?, ?, ?, ?, ?)',
        (customer_id, work_type, status, staff_name, date)
    )
    conn.commit()
    conn.close()
    
    return redirect(url_for('customer_detail', customer_id=customer_id))

@app.route('/update_work_status/<int:work_id>', methods=['POST'])
def update_work_status(work_id):
    """Update work status"""
    status = request.form['status']
    customer_id = request.form['customer_id']
    
    conn = get_db_connection()
    conn.execute('UPDATE work SET status = ? WHERE id = ?', (status, work_id))
    conn.commit()
    conn.close()
    
    return redirect(url_for('customer_detail', customer_id=customer_id))

# ─────────────────────────────────────────────────────────
# DOCUMENT MANAGEMENT ROUTES
# ─────────────────────────────────────────────────────────

@app.route('/upload_document/<int:customer_id>', methods=['POST'])
def upload_document(customer_id):
    """Upload document for a customer"""
    if 'document' not in request.files:
        return redirect(url_for('customer_detail', customer_id=customer_id))
    
    file = request.files['document']
    doc_name = request.form['doc_name']
    
    # If "Other" is selected, use custom document name
    if doc_name == 'Other':
        custom_doc_name = request.form.get('custom_doc_name', '').strip()
        if custom_doc_name:
            doc_name = custom_doc_name
    
    if file and file.filename and allowed_file(file.filename):
        # Create customer folder if doesn't exist
        customer_folder = os.path.join(app.config['UPLOAD_FOLDER'], str(customer_id))
        os.makedirs(customer_folder, exist_ok=True)
        
        # Save file
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        unique_filename = f"{timestamp}_{filename}"
        file_path = os.path.join(customer_folder, unique_filename)
        file.save(file_path)
        
        # Store relative path in database (use forward slashes)
        relative_path = f"{customer_id}/{unique_filename}"
        uploaded_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        conn = get_db_connection()
        conn.execute(
            'INSERT INTO document (customer_id, doc_name, file_path, uploaded_date) VALUES (?, ?, ?, ?)',
            (customer_id, doc_name, relative_path, uploaded_date)
        )
        conn.commit()
        conn.close()
    
    return redirect(url_for('customer_detail', customer_id=customer_id))

@app.route('/download_document/<int:doc_id>')
def download_document(doc_id):
    """Download document"""
    conn = get_db_connection()
    document = conn.execute('SELECT * FROM document WHERE id = ?', (doc_id,)).fetchone()
    conn.close()
    
    if not document:
        return "Document not found", 404
    
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], document['file_path'])
    return send_file(file_path, as_attachment=True)

@app.route('/view_document/<int:doc_id>')
def view_document(doc_id):
    """View document in browser"""
    conn = get_db_connection()
    document = conn.execute('SELECT * FROM document WHERE id = ?', (doc_id,)).fetchone()
    conn.close()
    
    if not document:
        return "Document not found", 404
    
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], document['file_path'])
    return send_file(file_path)

@app.route('/get_document_url/<int:doc_id>')
def get_document_url(doc_id):
    """Get full URL for document (for WhatsApp sharing)"""
    conn = get_db_connection()
    document = conn.execute('SELECT * FROM document WHERE id = ?', (doc_id,)).fetchone()
    conn.close()
    
    if not document:
        return jsonify({'error': 'Document not found'}), 404
    
    # Generate full URL for download
    download_url = url_for('download_document', doc_id=doc_id, _external=True)
    return jsonify({'url': download_url})

# ─────────────────────────────────────────────────────────
# DELETE ROUTES (OPTIONAL BUT USEFUL)
# ─────────────────────────────────────────────────────────

@app.route('/delete_document/<int:doc_id>', methods=['POST'])
def delete_document(doc_id):
    """Delete document"""
    customer_id = request.form['customer_id']
    
    conn = get_db_connection()
    document = conn.execute('SELECT * FROM document WHERE id = ?', (doc_id,)).fetchone()
    
    if document:
        # Delete file from filesystem
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], document['file_path'])
        if os.path.exists(file_path):
            os.remove(file_path)
        
        # Delete from database
        conn.execute('DELETE FROM document WHERE id = ?', (doc_id,))
        conn.commit()
    
    conn.close()
    return redirect(url_for('customer_detail', customer_id=customer_id))

# ─────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────

if __name__ == '__main__':
    # Initialize database on first run
    init_db()
    
    # Ensure upload folders exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    print("\n" + "="*60)
    print("  Sahu Mp Online Services")
    print("  Internal Staff Tool")
    print("="*60)
    print("\n  ✓ Server running at: http://localhost:5000")
    print("  ✓ Database: database.db")
    print("  ✓ Uploads: static/uploads/customers/")
    print("\n" + "="*60 + "\n")
    
    # Check if running on PythonAnywhere
    is_pythonanywhere = 'PYTHONANYWHERE_SITE' in os.environ or 'PYTHONANYWHERE_DOMAIN' in os.environ
    
    if is_pythonanywhere:
        # Running on PythonAnywhere - don't call app.run()
        pass
    else:
        # Running locally
        app.run(debug=True, host='0.0.0.0', port=5000)
