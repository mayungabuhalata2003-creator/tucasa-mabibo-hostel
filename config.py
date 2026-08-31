import os

basedir = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "tucasa-mabibo-dev-secret-key-change-me")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", f"sqlite:///{os.path.join(basedir, 'tucasa.db')}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # WhatsApp group invite link (can be changed by admin via Settings table too)
    WHATSAPP_GROUP_LINK = os.environ.get(
        "WHATSAPP_GROUP_LINK", "https://chat.whatsapp.com/YOUR_INVITE_CODE_HERE"
    )

    # Uploads
    UPLOAD_FOLDER = os.path.join(basedir, "static", "uploads", "logo")
    ALLOWED_LOGO_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}
    MAX_CONTENT_LENGTH = 2 * 1024 * 1024  # 2 MB max upload

    # Default admin (created automatically on first run if no admin exists)
    DEFAULT_ADMIN_EMAIL = os.environ.get("DEFAULT_ADMIN_EMAIL", "admin@tucasa.ac.tz")
    DEFAULT_ADMIN_PASSWORD = os.environ.get("DEFAULT_ADMIN_PASSWORD", "Admin@123")
    DEFAULT_ADMIN_NAME = os.environ.get("DEFAULT_ADMIN_NAME", "TUCASA Admin")
