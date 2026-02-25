from flask import Flask
from extensions import db, login_manager
from auth.routes import auth_bp
from user.routes import user_bp
from vendor.routes import vendor_bp
from admin.routes import admin_bp

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'eventmgmt_secret_2026'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///eventmgmt.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.user_login'
    login_manager.login_message_category = 'info'

    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(user_bp, url_prefix='/user')
    app.register_blueprint(vendor_bp, url_prefix='/vendor')
    app.register_blueprint(admin_bp, url_prefix='/admin')

    with app.app_context():
        db.create_all()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
