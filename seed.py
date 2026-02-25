"""
seed.py — Populate the EventHub database with demo data.
Run once: python seed.py
"""
from app import create_app
from extensions import db
from models import User, Vendor, Admin, Product

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    # ── ADMIN ──────────────────────────────────────────────
    admin = Admin(name='Super Admin', email='admin@eventhub.com')
    admin.set_password('admin123')
    db.session.add(admin)

    # ── VENDORS ────────────────────────────────────────────
    v1 = Vendor(name='Rahul Sharma', email='rahul@vendor.com', business_name='TechZone Store')
    v1.set_password('vendor123')

    v2 = Vendor(name='Priya Mehta', email='priya@vendor.com', business_name='Fashion Hub')
    v2.set_password('vendor123')

    db.session.add_all([v1, v2])
    db.session.flush()

    # ── PRODUCTS ───────────────────────────────────────────
    products = [
        Product(name='Wireless Headphones', description='Premium noise-cancelling headphones with 30hr battery life.', price=2499.00, stock=25, category='Electronics', vendor_id=v1.id),
        Product(name='Smart Watch', description='Track fitness, notifications, and more from your wrist.', price=5999.00, stock=10, category='Electronics', vendor_id=v1.id),
        Product(name='USB-C Hub', description='7-in-1 hub with HDMI, USB 3.0, and SD card slot.', price=1299.00, stock=50, category='Electronics', vendor_id=v1.id),
        Product(name='Casual T-Shirt', description='Soft cotton t-shirt available in multiple colors.', price=499.00, stock=100, category='Clothing', vendor_id=v2.id),
        Product(name='Denim Jacket', description='Classic denim jacket with modern slim fit.', price=1899.00, stock=30, category='Clothing', vendor_id=v2.id),
        Product(name='Running Shoes', description='Lightweight and breathable shoes for daily runs.', price=2999.00, stock=20, category='Footwear', vendor_id=v2.id),
    ]
    db.session.add_all(products)

    # ── USERS ──────────────────────────────────────────────
    u1 = User(name='Vaibhav Arora', email='user@eventhub.com', role='user')
    u1.set_password('user123')
    db.session.add(u1)

    db.session.commit()

    print("✅ Database seeded!")
    print("─" * 40)
    print("  Admin:  admin@eventhub.com  / admin123")
    print("  Vendor: rahul@vendor.com    / vendor123")
    print("  Vendor: priya@vendor.com    / vendor123")
    print("  User:   user@eventhub.com   / user123")
    print("─" * 40)
    print("  Admin Secret Code: ADMIN2026")
