from flask import Blueprint, render_template, redirect, url_for, flash, request, session
from flask_login import login_required, current_user
from extensions import db
from models import Product, RequestItem, Vendor
from functools import wraps

vendor_bp = Blueprint('vendor', __name__)

def vendor_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or session.get('role') != 'vendor':
            flash('Please log in as a vendor.', 'warning')
            return redirect(url_for('auth.vendor_login'))
        return f(*args, **kwargs)
    return decorated


# ─── VENDOR DASHBOARD ─────────────────────────────────────────
@vendor_bp.route('/dashboard')
@login_required
@vendor_required
def dashboard():
    products = Product.query.filter_by(vendor_id=current_user.id).all()
    requests = RequestItem.query.filter_by(status='pending').all()
    total_products = len(products)
    available = sum(1 for p in products if p.status == 'available')
    return render_template('vendor/dashboard.html', products=products,
                           requests=requests, total_products=total_products, available=available)


# ─── ADD ITEM ─────────────────────────────────────────────────
@vendor_bp.route('/add-item', methods=['GET', 'POST'])
@login_required
@vendor_required
def add_item():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        description = request.form.get('description', '').strip()
        price = float(request.form.get('price', 0))
        stock = int(request.form.get('stock', 0))
        category = request.form.get('category', '').strip()
        image_url = request.form.get('image_url', '').strip()
        product = Product(name=name, description=description, price=price,
                          stock=stock, category=category, image_url=image_url,
                          vendor_id=current_user.id, status='available')
        db.session.add(product)
        db.session.commit()
        flash(f'Product "{name}" added successfully!', 'success')
        return redirect(url_for('vendor.dashboard'))
    return render_template('vendor/add_item.html')


# ─── PRODUCT STATUS ───────────────────────────────────────────
@vendor_bp.route('/products')
@login_required
@vendor_required
def product_status():
    products = Product.query.filter_by(vendor_id=current_user.id).all()
    return render_template('vendor/product_status.html', products=products)


# ─── UPDATE PRODUCT ───────────────────────────────────────────
@vendor_bp.route('/update/<int:product_id>', methods=['GET', 'POST'])
@login_required
@vendor_required
def update_product(product_id):
    product = Product.query.get_or_404(product_id)
    if product.vendor_id != current_user.id:
        flash('Unauthorized.', 'danger')
        return redirect(url_for('vendor.dashboard'))
    if request.method == 'POST':
        product.name = request.form.get('name', product.name).strip()
        product.description = request.form.get('description', product.description).strip()
        product.price = float(request.form.get('price', product.price))
        product.stock = int(request.form.get('stock', product.stock))
        product.category = request.form.get('category', product.category).strip()
        product.image_url = request.form.get('image_url', product.image_url).strip()
        product.status = request.form.get('status', product.status)
        db.session.commit()
        flash('Product updated! State changed successfully.', 'success')
        return redirect(url_for('vendor.product_status'))
    return render_template('vendor/update_product.html', product=product)


# ─── DELETE PRODUCT ───────────────────────────────────────────
@vendor_bp.route('/delete/<int:product_id>', methods=['POST'])
@login_required
@vendor_required
def delete_product(product_id):
    product = Product.query.get_or_404(product_id)
    if product.vendor_id != current_user.id:
        flash('Unauthorized.', 'danger')
        return redirect(url_for('vendor.dashboard'))
    db.session.delete(product)
    db.session.commit()
    flash('Product deleted.', 'info')
    return redirect(url_for('vendor.product_status'))
