import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, current_app
from functools import wraps
from werkzeug.utils import secure_filename
from models.user import get_all_customers
from models.booking import get_all_bookings, update_booking_status
from models.service import get_all_services, add_service, update_service, delete_service
from models.contact import get_all_contacts
from models import get_db_connection

admin_bp = Blueprint('admin', __name__)

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash("Please log in as Admin to access this page.", "warning")
            return redirect(url_for('auth.login'))
        if session.get('user_role') != 'admin':
            flash("Access denied. Admin privileges required.", "danger")
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/admin/dashboard')
@admin_required
def dashboard():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # 1. Total Customers
    cursor.execute("SELECT COUNT(*) FROM users WHERE role = 'customer'")
    total_customers = cursor.fetchone()[0]
    
    # 2. Total Bookings
    cursor.execute("SELECT COUNT(*) FROM bookings")
    total_bookings = cursor.fetchone()[0]
    
    # 3. Active Bookings (Pending/Approved)
    cursor.execute("SELECT COUNT(*) FROM bookings WHERE status IN ('Pending', 'Approved')")
    active_bookings = cursor.fetchone()[0]
    
    # 4. Total Revenue (Approved or Completed bookings)
    cursor.execute(
        """SELECT SUM(s.price) FROM bookings b 
           JOIN services s ON b.service_id = s.id 
           WHERE b.status IN ('Approved', 'Completed')"""
    )
    total_revenue = cursor.fetchone()[0] or 0.0
    
    # Recent Bookings (limit to 5)
    cursor.execute(
        """SELECT b.id, b.event_date, b.time_slot, b.status, s.service_name, u.name as customer_name
           FROM bookings b
           JOIN services s ON b.service_id = s.id
           JOIN users u ON b.user_id = u.id
           ORDER BY b.id DESC LIMIT 5"""
    )
    recent_bookings = cursor.fetchall()
    
    # Recent Contacts (limit to 5)
    cursor.execute("SELECT * FROM contacts ORDER BY id DESC LIMIT 5")
    recent_contacts = cursor.fetchall()
    
    conn.close()
    
    return render_template(
        'admin/dashboard.html',
        total_customers=total_customers,
        total_bookings=total_bookings,
        active_bookings=active_bookings,
        total_revenue=total_revenue,
        recent_bookings=recent_bookings,
        recent_contacts=recent_contacts
    )

@admin_bp.route('/admin/customers')
@admin_required
def customers():
    all_customers = get_all_customers()
    return render_template('admin/customers.html', customers=all_customers)

@admin_bp.route('/admin/bookings', methods=['GET', 'POST'])
@admin_required
def bookings():
    if request.method == 'POST':
        booking_id = request.form.get('booking_id', type=int)
        action = request.form.get('action') # 'Approve', 'Reject', 'Complete'
        
        status_map = {
            'approve': 'Approved',
            'reject': 'Rejected',
            'complete': 'Completed'
        }
        
        new_status = status_map.get(action.lower())
        if new_status and booking_id:
            if update_booking_status(booking_id, new_status):
                flash(f"Booking status updated to '{new_status}' successfully.", "success")
            else:
                flash("Failed to update booking status.", "danger")
        return redirect(url_for('admin.bookings'))
        
    all_bookings = get_all_bookings()
    return render_template('admin/bookings.html', bookings=all_bookings)

@admin_bp.route('/admin/services', methods=['GET', 'POST'])
@admin_required
def services():
    if request.method == 'POST':
        action = request.form.get('action') # 'add', 'edit', 'delete'
        
        if action == 'add':
            service_name = request.form.get('service_name')
            description = request.form.get('description')
            price = request.form.get('price')
            
            if not service_name or not price:
                flash("Service Name and Price are required.", "danger")
            else:
                add_service(service_name, description, price)
                flash("Service added successfully.", "success")
                
        elif action == 'edit':
            service_id = request.form.get('service_id', type=int)
            service_name = request.form.get('service_name')
            description = request.form.get('description')
            price = request.form.get('price')
            
            if not service_id or not service_name or not price:
                flash("All fields are required for edit.", "danger")
            else:
                update_service(service_id, service_name, description, price)
                flash("Service updated successfully.", "success")
                
        elif action == 'delete':
            service_id = request.form.get('service_id', type=int)
            if service_id:
                delete_service(service_id)
                flash("Service deleted successfully.", "success")
                
        return redirect(url_for('admin.services'))
        
    all_services = get_all_services()
    return render_template('admin/services.html', services=all_services)

@admin_bp.route('/admin/gallery', methods=['GET', 'POST'])
@admin_required
def gallery():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    if request.method == 'POST':
        image_name = request.form.get('image_name')
        file = request.files.get('file')
        
        if not image_name or not file or file.filename == '':
            flash("Image name and file are required.", "danger")
        else:
            filename = secure_filename(file.filename)
            # Make sure upload folder exists
            os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)
            file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)
            
            # Save to gallery DB using relative web path
            db_path = f"/uploads/{filename}"
            cursor.execute(
                "INSERT INTO gallery (image_name, image_path) VALUES (?, ?)",
                (image_name, db_path)
            )
            conn.commit()
            flash("Image uploaded and added to portfolio successfully.", "success")
            
        return redirect(url_for('admin.gallery'))
        
    # Get all items in gallery for management
    cursor.execute("SELECT * FROM gallery ORDER BY id DESC")
    items = cursor.fetchall()
    conn.close()
    
    return render_template('gallery.html', gallery_items=items, admin_mode=True)

@admin_bp.route('/admin/contacts')
@admin_required
def contacts():
    all_contacts = get_all_contacts()
    return render_template('admin/contacts.html', contacts=all_contacts)
