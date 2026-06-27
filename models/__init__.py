import os
import sqlite3
from werkzeug.security import generate_password_hash

if os.environ.get('VERCEL'):
    DB_PATH = '/tmp/database.db'
else:
    DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'database.db')
SCHEMA_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'schema.sql')

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def init_db():
    conn = get_db_connection()
    with open(SCHEMA_PATH, 'r') as f:
        conn.executescript(f.read())
    
    # Check if admin already exists
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email = ?", ('admin@digitaldreams.com',))
    admin = cursor.fetchone()
    
    if not admin:
        hashed_password = generate_password_hash('admin123')
        cursor.execute(
            "INSERT INTO users (name, email, password, role) VALUES (?, ?, ?, ?)",
            ('Studio Admin', 'admin@digitaldreams.com', hashed_password, 'admin')
        )
        print("Admin user seeded.")
        
    # Check if services already exist
    cursor.execute("SELECT COUNT(*) FROM services")
    if cursor.fetchone()[0] == 0:
        services = [
            ("Portrait Photography", "High-quality solo portraits with professional studio lighting and editing.", 1500.0),
            ("Wedding Shoot", "Complete coverage of your special day, including pre-wedding portraits and wedding event.", 45000.0),
            ("Product Shoot", "Professional product photography for catalogs and e-commerce websites.", 5000.0),
            ("Family Event Coverage", "Birthday parties, anniversaries, and family get-togethers.", 12000.0)
        ]
        cursor.executemany(
            "INSERT INTO services (service_name, description, price) VALUES (?, ?, ?)",
            services
        )
        print("Default services seeded.")
        
    # Check if gallery already exists
    cursor.execute("SELECT COUNT(*) FROM gallery")
    if cursor.fetchone()[0] == 0:
        gallery_items = [
            ("Classic Portrait", "/static/images/portrait.jpg"),
            ("Elegant Wedding", "/static/images/wedding.jpg"),
            ("Modern Product Capture", "/static/images/product.jpg"),
            ("Warm Family Moments", "/static/images/family.jpg")
        ]
        cursor.executemany(
            "INSERT INTO gallery (image_name, image_path) VALUES (?, ?)",
            gallery_items
        )
        print("Default gallery items seeded.")
        
    conn.commit()
    conn.close()
    print("Database initialized successfully.")
