// ═══════════════════════════════════════════════════════════════
// MP Online / Cyber Café Management System
// JavaScript for interactivity
// ═══════════════════════════════════════════════════════════════

document.addEventListener('DOMContentLoaded', function() {
    
    // ───────────────────────────────────────────────────────────────
    // WhatsApp Sharing Functionality
    // ───────────────────────────────────────────────────────────────
    
    const whatsappButtons = document.querySelectorAll('.share-whatsapp');
    
    whatsappButtons.forEach(button => {
        button.addEventListener('click', async function() {
            const docId = this.getAttribute('data-doc-id');
            
            try {
                // Get the document URL from backend
                const response = await fetch(`/get_document_url/${docId}`);
                const data = await response.json();
                
                if (data.url) {
                    // Construct WhatsApp share URL
                    const message = `Document from MP Online Cyber Café: ${data.url}`;
                    const whatsappUrl = `https://wa.me/?text=${encodeURIComponent(message)}`;
                    
                    // Open WhatsApp in new window
                    window.open(whatsappUrl, '_blank');
                } else {
                    alert('Error: Could not get document URL');
                }
            } catch (error) {
                console.error('Error sharing to WhatsApp:', error);
                alert('Error sharing document. Please try again.');
            }
        });
    });
    
    // ───────────────────────────────────────────────────────────────
    // Form Validation Enhancement
    // ───────────────────────────────────────────────────────────────
    
    // Mobile number validation
    const mobileInputs = document.querySelectorAll('input[type="tel"]');
    mobileInputs.forEach(input => {
        input.addEventListener('input', function() {
            // Remove non-digit characters
            this.value = this.value.replace(/\D/g, '');
            
            // Limit to 10 digits
            if (this.value.length > 10) {
                this.value = this.value.slice(0, 10);
            }
        });
    });
    
    // ───────────────────────────────────────────────────────────────
    // File Upload Preview & Validation
    // ───────────────────────────────────────────────────────────────
    
    const fileInputs = document.querySelectorAll('input[type="file"]');
    fileInputs.forEach(input => {
        input.addEventListener('change', function() {
            const file = this.files[0];
            
            if (file) {
                // Check file size (16MB max)
                const maxSize = 16 * 1024 * 1024; // 16MB in bytes
                if (file.size > maxSize) {
                    alert('File size exceeds 16MB. Please choose a smaller file.');
                    this.value = '';
                    return;
                }
                
                // Check file type
                const allowedTypes = ['image/jpeg', 'image/jpg', 'image/png', 'application/pdf'];
                if (!allowedTypes.includes(file.type)) {
                    alert('Invalid file type. Please upload PDF, JPG, or PNG files only.');
                    this.value = '';
                    return;
                }
                
                console.log(`File selected: ${file.name} (${(file.size / 1024 / 1024).toFixed(2)} MB)`);
            }
        });
    });
    
    // ───────────────────────────────────────────────────────────────
    // Auto-close alerts after 5 seconds
    // ───────────────────────────────────────────────────────────────
    
    const alerts = document.querySelectorAll('.alert:not(.alert-info)');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.transition = 'opacity 0.5s';
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 500);
        }, 5000);
    });
    
    // ───────────────────────────────────────────────────────────────
    // Confirm before deleting
    // ───────────────────────────────────────────────────────────────
    
    const deleteButtons = document.querySelectorAll('[data-action="delete"]');
    deleteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to delete this item?')) {
                e.preventDefault();
            }
        });
    });
    
    // ───────────────────────────────────────────────────────────────
    // Search debouncing (optional enhancement)
    // ───────────────────────────────────────────────────────────────
    
    const searchInput = document.querySelector('input[name="search"]');
    if (searchInput) {
        let searchTimeout;
        
        searchInput.addEventListener('input', function() {
            // Clear previous timeout
            clearTimeout(searchTimeout);
            
            // Set new timeout for auto-submit after 500ms of no typing
            searchTimeout = setTimeout(() => {
                document.getElementById('filterForm').submit();
            }, 500);
        });
    }
    
    // ───────────────────────────────────────────────────────────────
    // Customer card click animation
    // ───────────────────────────────────────────────────────────────
    
    const customerCards = document.querySelectorAll('.customer-card');
    customerCards.forEach(card => {
        card.addEventListener('click', function() {
            this.style.transform = 'scale(0.98)';
            setTimeout(() => {
                this.style.transform = '';
            }, 100);
        });
    });
    
    // ───────────────────────────────────────────────────────────────
    // Modal auto-focus on input fields
    // ───────────────────────────────────────────────────────────────
    
    const modals = document.querySelectorAll('.modal');
    modals.forEach(modal => {
        modal.addEventListener('shown.bs.modal', function() {
            const firstInput = this.querySelector('input, select, textarea');
            if (firstInput) {
                firstInput.focus();
            }
        });
    });
    
    // ───────────────────────────────────────────────────────────────
    // Print functionality (optional)
    // ───────────────────────────────────────────────────────────────
    
    window.printCustomerDetails = function() {
        window.print();
    };
    
    // ───────────────────────────────────────────────────────────────
    // Keyboard shortcuts
    // ───────────────────────────────────────────────────────────────
    
    document.addEventListener('keydown', function(e) {
        // Ctrl/Cmd + K: Focus search
        if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
            e.preventDefault();
            const searchInput = document.querySelector('input[name="search"]');
            if (searchInput) {
                searchInput.focus();
                searchInput.select();
            }
        }
        
        // Escape: Clear search
        if (e.key === 'Escape') {
            const searchInput = document.querySelector('input[name="search"]');
            if (searchInput && document.activeElement === searchInput) {
                searchInput.value = '';
                document.getElementById('filterForm').submit();
            }
        }
    });
    
    // ───────────────────────────────────────────────────────────────
    // Loading spinner for form submissions
    // ───────────────────────────────────────────────────────────────
    
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function() {
            const submitBtn = this.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Processing...';
            }
        });
    });
    
    // ───────────────────────────────────────────────────────────────
    // Console welcome message
    // ───────────────────────────────────────────────────────────────
    
    console.log('%c MP Online & Cyber Café Management System ', 
                'background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 10px 20px; font-size: 16px; font-weight: bold;');
    console.log('%c Internal Staff Tool - Developed for efficient customer management ', 
                'color: #666; font-size: 12px;');
    
});

// ═══════════════════════════════════════════════════════════════
// Utility Functions
// ═══════════════════════════════════════════════════════════════

// Format date to readable format
function formatDate(dateString) {
    const date = new Date(dateString);
    const options = { year: 'numeric', month: 'short', day: 'numeric' };
    return date.toLocaleDateString('en-IN', options);
}

// Copy text to clipboard
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        console.log('Copied to clipboard:', text);
        showNotification('Copied to clipboard!', 'success');
    }).catch(err => {
        console.error('Failed to copy:', err);
    });
}

// Show notification (simple)
function showNotification(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show position-fixed top-0 start-50 translate-middle-x mt-3`;
    alertDiv.style.zIndex = '9999';
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    document.body.appendChild(alertDiv);
    
    setTimeout(() => {
        alertDiv.style.opacity = '0';
        setTimeout(() => alertDiv.remove(), 300);
    }, 3000);
}
