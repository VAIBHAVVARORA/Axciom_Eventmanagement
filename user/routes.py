from flask import Blueprint, render_template, redirect, url_for, flash, request, session
from flask_login import login_required, current_user
from extensions import db
from models import Product, CartItem, Order, OrderItem, RequestItem, Vendor
from functools import wraps

user_bp = Blueprint('user', __name__)

def user_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or session.get('role') in ('admin', 'vendor'):
            flash('Please log in as a user.', 'warning')
            return redirect(url_for('auth.user_login'))
        return f(*args, **kwargs)
    return decorated


# ─── USER PORTAL ──────────────────────────────────────────────
@user_bp.route('/portal')
@login_required
@user_required
def portal():
    categories = db.session.query(Product.category).distinct().all()
    categories = [c[0] for c in categories if c[0]]
    return render_template('user/portal.html', categories=categories)


# ─── PRODUCTS ─────────────────────────────────────────────────
@user_bp.route('/products')
@login_required
@user_required
def products():
    category = request.args.get('category', '')
    search = request.args.get('search', '')
    query = Product.query.filter_by(status='available')
    if category:
        query = query.filter_by(category=category)
    if search:
        query = query.filter(Product.name.ilike(f'%{search}%'))
    products = query.all()
    categories = db.session.query(Product.category).distinct().all()
    categories = [c[0] for c in categories if c[0]]
    return render_template('user/products.html', products=products, categories=categories, selected_category=category, search=search)


# ─── CART ─────────────────────────────────────────────────────
@user_bp.route('/cart')
@login_required
@user_required
def cart():
    items = CartItem.query.filter_by(user_id=current_user.id).all()
    total = sum(i.product.price * i.quantity for i in items)
    return render_template('user/cart.html', items=items, total=total)


@user_bp.route('/cart/add/<int:product_id>', methods=['POST'])
@login_required
@user_required
def add_to_cart(product_id):
    product = Product.query.get_or_404(product_id)
    qty = int(request.form.get('quantity', 1))
    existing = CartItem.query.filter_by(user_id=current_user.id, product_id=product_id).first()
    if existing:
        existing.quantity += qty
    else:
        item = CartItem(user_id=current_user.id, product_id=product_id, quantity=qty)
        db.session.add(item)
    db.session.commit()
    flash(f'"{product.name}" added to cart!', 'success')
    return redirect(url_for('user.products'))


@user_bp.route('/cart/remove/<int:item_id>', methods=['POST'])
@login_required
@user_required
def remove_from_cart(item_id):
    item = CartItem.query.get_or_404(item_id)
    if item.user_id != current_user.id:
        flash('Unauthorized.', 'danger')
        return redirect(url_for('user.cart'))
    db.session.delete(item)
    db.session.commit()
    flash('Item removed from cart.', 'info')
    return redirect(url_for('user.cart'))


@user_bp.route('/cart/update/<int:item_id>', methods=['POST'])
@login_required
@user_required
def update_cart(item_id):
    item = CartItem.query.get_or_404(item_id)
    qty = int(request.form.get('quantity', 1))
    if qty <= 0:
        db.session.delete(item)
    else:
        item.quantity = qty
    db.session.commit()
    return redirect(url_for('user.cart'))


# ─── CHECKOUT ─────────────────────────────────────────────────
@user_bp.route('/checkout', methods=['GET', 'POST'])
@login_required
@user_required
def checkout():
    items = CartItem.query.filter_by(user_id=current_user.id).all()
    if not items:
        flash('Your cart is empty.', 'warning')
        return redirect(url_for('user.cart'))
    total = sum(i.product.price * i.quantity for i in items)
    if request.method == 'POST':
        address = request.form.get('address', '').strip()
        payment = request.form.get('payment_method', 'cash')
        order = Order(user_id=current_user.id, total_amount=total,
                      payment_method=payment, shipping_address=address, status='pending')
        db.session.add(order)
        db.session.flush()
        for ci in items:
            oi = OrderItem(order_id=order.id, product_id=ci.product_id,
                           quantity=ci.quantity, unit_price=ci.product.price)
            db.session.add(oi)
            db.session.delete(ci)
        db.session.commit()
        return redirect(url_for('user.success', order_id=order.id))
    return render_template('user/checkout.html', items=items, total=total)


# ─── SUCCESS ──────────────────────────────────────────────────
@user_bp.route('/success/<int:order_id>')
@login_required
@user_required
def success(order_id):
    order = Order.query.get_or_404(order_id)
    return render_template('user/success.html', order=order)


# ─── ORDER STATUS ─────────────────────────────────────────────
@user_bp.route('/orders')
@login_required
@user_required
def order_status():
    orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.created_at.desc()).all()
    return render_template('user/order_status.html', orders=orders)


# ─── REQUEST ITEM ─────────────────────────────────────────────
@user_bp.route('/request', methods=['GET', 'POST'])
@login_required
@user_required
def request_item():
    if request.method == 'POST':
        item_name = request.form.get('item_name', '').strip()
        description = request.form.get('description', '').strip()
        category = request.form.get('category', '').strip()
        req = RequestItem(user_id=current_user.id, item_name=item_name,
                          description=description, category=category)
        db.session.add(req)
        db.session.commit()
        flash('Your request has been submitted to vendors!', 'success')
        return redirect(url_for('user.portal'))
    vendors = Vendor.query.filter_by(is_active=True).all()
    return render_template('user/request_item.html', vendors=vendors)
