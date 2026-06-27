from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.service import get_all_services
from models.contact import create_contact
from models import get_db_connection

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    # Fetch a few services for preview
    services = get_all_services()[:3]
    return render_template('index.html', services=services)

@main_bp.route('/about')
def about():
    return render_template('about.html')

@main_bp.route('/services')
def services():
    all_services = get_all_services()
    return render_template('services.html', services=all_services)

@main_bp.route('/gallery')
def gallery():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM gallery")
    items = cursor.fetchall()
    conn.close()
    return render_template('gallery.html', gallery_items=items)

@main_bp.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        
        if not name or not email or not message:
            flash("All fields are required.", "danger")
        else:
            create_contact(name, email, message)
            flash("Thank you for contacting us! We will get back to you soon.", "success")
            return redirect(url_for('main.contact'))
            
    return render_template('contact.html')
