from flask import Blueprint, render_template, redirect, url_for, flash, request, session
from flask_login import login_required, current_user
from extensions import db
from models import User, Vendor, Product, Order, RequestItem
from functools import wraps

admin_bp = Blueprint('admin', __name__)

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or session.get('role') != 'admin':
            flash('Admin access required.', 'danger')
            return redirect(url_for('auth.admin_login'))
        return f(*args, **kwargs)
    return decorated


# ─── ADMIN DASHBOARD ──────────────────────────────────────────
@admin_bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    total_users = User.query.count()
    total_vendors = Vendor.query.count()
    total_products = Product.query.count()
    total_orders = Order.query.count()
    pending_orders = Order.query.filter_by(status='pending').count()
    recent_orders = Order.query.order_by(Order.created_at.desc()).limit(5).all()
    return render_template('admin/dashboard.html',
                           total_users=total_users, total_vendors=total_vendors,
                           total_products=total_products, total_orders=total_orders,
                           pending_orders=pending_orders, recent_orders=recent_orders)


# ─── MAINTAIN USERS ───────────────────────────────────────────
@admin_bp.route('/users')
@login_required
@admin_required
def maintain_users():
    search = request.args.get('search', '')
    query = User.query
    if search:
        query = query.filter(User.name.ilike(f'%{search}%') | User.email.ilike(f'%{search}%'))
    users = query.order_by(User.created_at.desc()).all()
    return render_template('admin/maintain_users.html', users=users, search=search)


@admin_bp.route('/users/toggle/<int:user_id>', methods=['POST'])
@login_required
@admin_required
def toggle_user(user_id):
    user = User.query.get_or_404(user_id)
    user.is_active_user = not user.is_active_user
    db.session.commit()
    status = 'activated' if user.is_active_user else 'deactivated'
    flash(f'User {user.name} has been {status}.', 'success')
    return redirect(url_for('admin.maintain_users'))


@admin_bp.route('/users/delete/<int:user_id>', methods=['POST'])
@login_required
@admin_required
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    flash('User deleted.', 'info')
    return redirect(url_for('admin.maintain_users'))


# ─── MAINTAIN VENDORS ─────────────────────────────────────────
@admin_bp.route('/vendors')
@login_required
@admin_required
def maintain_vendors():
    search = request.args.get('search', '')
    query = Vendor.query
    if search:
        query = query.filter(Vendor.name.ilike(f'%{search}%') | Vendor.email.ilike(f'%{search}%'))
    vendors = query.order_by(Vendor.created_at.desc()).all()
    return render_template('admin/maintain_vendors.html', vendors=vendors, search=search)


@admin_bp.route('/vendors/toggle/<int:vendor_id>', methods=['POST'])
@login_required
@admin_required
def toggle_vendor(vendor_id):
    vendor = Vendor.query.get_or_404(vendor_id)
    vendor.is_active = not vendor.is_active
    db.session.commit()
    status = 'activated' if vendor.is_active else 'deactivated'
    flash(f'Vendor {vendor.name} has been {status}.', 'success')
    return redirect(url_for('admin.maintain_vendors'))


@admin_bp.route('/vendors/delete/<int:vendor_id>', methods=['POST'])
@login_required
@admin_required
def delete_vendor(vendor_id):
    vendor = Vendor.query.get_or_404(vendor_id)
    db.session.delete(vendor)
    db.session.commit()
    flash('Vendor deleted.', 'info')
    return redirect(url_for('admin.maintain_vendors'))


# ─── ADMIN: ALL ORDERS ────────────────────────────────────────
@admin_bp.route('/orders')
@login_required
@admin_required
def all_orders():
    status_filter = request.args.get('status', '')
    query = Order.query
    if status_filter:
        query = query.filter_by(status=status_filter)
    orders = query.order_by(Order.created_at.desc()).all()
    return render_template('admin/all_orders.html', orders=orders, status_filter=status_filter)


@admin_bp.route('/orders/update/<int:order_id>', methods=['POST'])
@login_required
@admin_required
def update_order_status(order_id):
    order = Order.query.get_or_404(order_id)
    order.status = request.form.get('status', order.status)
    db.session.commit()
    flash('Order status updated.', 'success')
    return redirect(url_for('admin.all_orders'))
