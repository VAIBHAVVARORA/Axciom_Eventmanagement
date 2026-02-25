from flask import Blueprint, render_template, redirect, url_for, flash, request, session
from flask_login import login_user, logout_user, login_required, current_user
from extensions import db
from models import User, Vendor, Admin

auth_bp = Blueprint('auth', __name__)

# ─── USER LOGIN ───────────────────────────────────────────────
@auth_bp.route('/user/login', methods=['GET', 'POST'])
def user_login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        user = User.query.filter_by(email=email, role='user').first()
        if user and user.check_password(password) and user.is_active_user:
            login_user(user)
            return redirect(url_for('user.portal'))
        flash('Invalid email or password.', 'danger')
    return render_template('auth/user_login.html')


@auth_bp.route('/user/signup', methods=['GET', 'POST'])
def user_signup():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        if User.query.filter_by(email=email).first():
            flash('Email already registered.', 'warning')
            return redirect(url_for('auth.user_signup'))
        user = User(name=name, email=email, role='user')
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        flash('Account created! Please log in.', 'success')
        return redirect(url_for('auth.user_login'))
    return render_template('auth/user_signup.html')


# ─── VENDOR LOGIN ─────────────────────────────────────────────
@auth_bp.route('/vendor/login', methods=['GET', 'POST'])
def vendor_login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        vendor = Vendor.query.filter_by(email=email).first()
        if vendor and vendor.check_password(password) and vendor.is_active:
            login_user(vendor)
            session['role'] = 'vendor'
            return redirect(url_for('vendor.dashboard'))
        flash('Invalid email or password.', 'danger')
    return render_template('auth/vendor_login.html')


# ─── ADMIN LOGIN ──────────────────────────────────────────────
@auth_bp.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        admin = Admin.query.filter_by(email=email).first()
        if admin and admin.check_password(password):
            login_user(admin)
            session['role'] = 'admin'
            return redirect(url_for('admin.dashboard'))
        flash('Invalid credentials.', 'danger')
    return render_template('auth/admin_login.html')


@auth_bp.route('/admin/signup', methods=['GET', 'POST'])
def admin_signup():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        secret = request.form.get('secret_code', '')
        if secret != 'ADMIN2026':
            flash('Invalid admin secret code.', 'danger')
            return redirect(url_for('auth.admin_signup'))
        if Admin.query.filter_by(email=email).first():
            flash('Email already registered.', 'warning')
            return redirect(url_for('auth.admin_signup'))
        admin = Admin(name=name, email=email)
        admin.set_password(password)
        db.session.add(admin)
        db.session.commit()
        flash('Admin account created!', 'success')
        return redirect(url_for('auth.admin_login'))
    return render_template('auth/admin_signup.html')


# ─── LOGOUT ───────────────────────────────────────────────────
@auth_bp.route('/logout')
@login_required
def logout():
    role = session.pop('role', 'user')
    logout_user()
    flash('You have been logged out.', 'info')
    if role == 'admin':
        return redirect(url_for('auth.admin_login'))
    elif role == 'vendor':
        return redirect(url_for('auth.vendor_login'))
    return redirect(url_for('auth.user_login'))
