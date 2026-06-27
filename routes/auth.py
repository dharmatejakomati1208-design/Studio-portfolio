from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models.user import create_user, verify_user_login, get_user_by_email

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if 'user_id' in session:
        return redirect_dashboard()
        
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        if not name or not email or not password or not confirm_password:
            flash("All fields are required.", "danger")
        elif password != confirm_password:
            flash("Passwords do not match.", "danger")
        elif get_user_by_email(email):
            flash("Email already registered.", "danger")
        else:
            user_id = create_user(name, email, password, role='customer')
            if user_id:
                flash("Registration successful! Please log in.", "success")
                return redirect(url_for('auth.login'))
            else:
                flash("An error occurred during registration. Please try again.", "danger")
                
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect_dashboard()
        
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if not email or not password:
            flash("Please enter email and password.", "danger")
        else:
            user = verify_user_login(email, password)
            if user:
                session['user_id'] = user['id']
                session['user_name'] = user['name']
                session['user_role'] = user['role']
                
                flash(f"Welcome back, {user['name']}!", "success")
                if user['role'] == 'admin':
                    return redirect(url_for('admin.dashboard'))
                else:
                    return redirect(url_for('booking.dashboard'))
            else:
                flash("Invalid email or password.", "danger")
                
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    flash("You have logged out.", "success")
    return redirect(url_for('main.index'))

def redirect_dashboard():
    if session.get('user_role') == 'admin':
        return redirect(url_for('admin.dashboard'))
    return redirect(url_for('booking.dashboard'))
