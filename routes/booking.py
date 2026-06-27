from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from functools import wraps
from models.service import get_all_services
from models.booking import create_booking, get_bookings_by_user, get_booking_by_id, get_booked_slots, get_all_slots, is_slot_available

booking_bp = Blueprint('booking', __name__)

def customer_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash("Please log in to access this page.", "warning")
            return redirect(url_for('auth.login'))
        if session.get('user_role') != 'customer':
            flash("Access denied. Customer dashboard only.", "danger")
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@booking_bp.route('/customer/dashboard')
@customer_required
def dashboard():
    user_id = session['user_id']
    bookings = get_bookings_by_user(user_id)
    return render_template('customer/dashboard.html', bookings=bookings)

@booking_bp.route('/booking', methods=['GET', 'POST'])
@customer_required
def create():
    services = get_all_services()
    slots = get_all_slots()
    
    # Pre-select service from query parameters if available
    preselected_service_id = request.args.get('service_id', type=int)
    
    if request.method == 'POST':
        user_id = session['user_id']
        service_id = request.form.get('service_id', type=int)
        event_date = request.form.get('event_date')
        time_slot = request.form.get('time_slot')
        
        if not service_id or not event_date or not time_slot:
            flash("All fields are required.", "danger")
        elif not is_slot_available(event_date, time_slot):
            flash("This time slot is already booked. Please choose another slot.", "danger")
        else:
            booking_id = create_booking(user_id, service_id, event_date, time_slot)
            if booking_id:
                flash("Booking request submitted successfully!", "success")
                return redirect(url_for('booking.dashboard'))
            else:
                flash("An error occurred while placing your booking. Please try again.", "danger")
                
    return render_template('booking.html', services=services, slots=slots, preselected_service_id=preselected_service_id)

@booking_bp.route('/booking/<int:booking_id>')
@customer_required
def status(booking_id):
    booking = get_booking_by_id(booking_id)
    if not booking:
        flash("Booking not found.", "danger")
        return redirect(url_for('booking.dashboard'))
        
    # Check that booking belongs to current customer
    if booking['user_id'] != session['user_id']:
        flash("Access denied.", "danger")
        return redirect(url_for('booking.dashboard'))
        
    return render_template('customer/booking_status.html', booking=booking)

@booking_bp.route('/api/booked-slots')
@customer_required
def api_booked_slots():
    """
    Returns list of booked slots for a given date in JSON format.
    Used by JavaScript to disable already-booked slots.
    """
    event_date = request.args.get('date')
    if not event_date:
        return jsonify([])
    booked = get_booked_slots(event_date)
    return jsonify(booked)
