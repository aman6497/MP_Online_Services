#!/bin/bash

# Quick deployment script for PythonAnywhere
# Run this in PythonAnywhere Bash console after uploading code

echo "═══════════════════════════════════════════════════════════════"
echo "  MP Online - PythonAnywhere Setup Script"
echo "═══════════════════════════════════════════════════════════════"
echo ""

# Navigate to project directory
cd ~/MpOnline || exit 1

echo "✓ In project directory"

# Create virtual environment
echo "Creating virtual environment..."
python3.10 -m venv venv
echo "✓ Virtual environment created"

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
echo "✓ Dependencies installed"

# Create uploads directory
echo "Creating upload directories..."
mkdir -p static/uploads/customers
chmod -R 755 static/uploads
echo "✓ Upload directories ready"

# Initialize database
echo "Initializing database..."
python -c "from app import init_db; init_db()"
echo "✓ Database initialized"

echo ""
echo "═══════════════════════════════════════════════════════════════"
echo "  Setup Complete!"
echo "═══════════════════════════════════════════════════════════════"
echo ""
echo "Next steps:"
echo "1. Go to Web tab in PythonAnywhere"
echo "2. Configure WSGI file (see PYTHONANYWHERE_DEPLOY.md)"
echo "3. Set virtualenv path to: /home/$(whoami)/MpOnline/venv"
echo "4. Add static files mapping"
echo "5. Click Reload"
echo ""
echo "Your app will be at: https://$(whoami).pythonanywhere.com"
echo ""
