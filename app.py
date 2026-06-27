import os
from flask import Flask, send_from_directory
from models import init_db
from routes.main import main_bp
from routes.auth import auth_bp
from routes.booking import booking_bp
from routes.admin import admin_bp

app = Flask(__name__)
app.secret_key = 'digital_dreams_secret_key_123!'

# Configurations
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if os.environ.get('VERCEL'):
    UPLOAD_FOLDER = '/tmp/uploads'
else:
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload size

# Register Blueprints
app.register_blueprint(main_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(booking_bp)
app.register_blueprint(admin_bp)

# Initialize database on startup for serverless environment
if os.environ.get('VERCEL'):
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    init_db()

# Route to serve uploads
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# Initialize database on startup
if __name__ == '__main__':
    # Ensure uploads folder exists
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
