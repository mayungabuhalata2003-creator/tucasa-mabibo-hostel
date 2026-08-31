import os

from flask import Flask
from flask_login import current_user

from config import Config
from extensions import db, login_manager, csrf
from models import User, Setting


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Init extensions
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    # Register blueprints
    from routes.auth import auth_bp
    from routes.main import main_bp
    from routes.member import member_bp
    from routes.admin import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(member_bp)
    app.register_blueprint(admin_bp)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Inject logo path + current year into all templates
    @app.context_processor
    def inject_globals():
        logo_path = None
        try:
            logo_path = Setting.get("logo_path")
        except Exception:
            pass
        import datetime

        return {
            "site_logo": logo_path,
            "current_year": datetime.datetime.now().year,
            "assoc_name": "TUCASA - Mabibo Hostel",
        }

    # Error handlers
    @app.errorhandler(403)
    def forbidden(e):
        return (
            "<h3 style='font-family:sans-serif;text-align:center;margin-top:80px;'>"
            "403 - Huna ruhusa ya kufikia ukurasa huu.</h3>",
            403,
        )

    @app.errorhandler(404)
    def not_found(e):
        return (
            "<h3 style='font-family:sans-serif;text-align:center;margin-top:80px;'>"
            "404 - Ukurasa haukupatikana.</h3>",
            404,
        )

    with app.app_context():
        db.create_all()
        _create_default_admin(app)

    return app


def _create_default_admin(app):
    """Create a default admin account on first run if none exists."""
    admin_exists = User.query.filter_by(role="admin").first()
    if not admin_exists:
        admin = User(
            jina=app.config["DEFAULT_ADMIN_NAME"],
            email=app.config["DEFAULT_ADMIN_EMAIL"],
            role="admin",
        )
        admin.set_password(app.config["DEFAULT_ADMIN_PASSWORD"])
        db.session.add(admin)
        db.session.commit()
        print("=" * 60)
        print("Default admin account created:")
        print(f"  Email:    {app.config['DEFAULT_ADMIN_EMAIL']}")
        print(f"  Password: {app.config['DEFAULT_ADMIN_PASSWORD']}")
        print("  Please change this password after first login!")
        print("=" * 60)


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
