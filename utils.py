import os
import uuid
from functools import wraps

from flask import abort, current_app
from flask_login import current_user


def admin_required(f):
    """Decorator: only allow access to logged-in admin users."""

    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            abort(401)
        if not current_user.is_admin:
            abort(403)
        return f(*args, **kwargs)

    return decorated_function


def allowed_logo_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in current_app.config["ALLOWED_LOGO_EXTENSIONS"]
    )


def save_logo_file(file_storage):
    """Save an uploaded logo image with a unique filename. Returns relative path or None."""
    if not file_storage or file_storage.filename == "":
        return None
    if not allowed_logo_file(file_storage.filename):
        return None

    ext = file_storage.filename.rsplit(".", 1)[1].lower()
    unique_name = f"{uuid.uuid4().hex}.{ext}"
    upload_folder = current_app.config["UPLOAD_FOLDER"]
    os.makedirs(upload_folder, exist_ok=True)
    filepath = os.path.join(upload_folder, unique_name)
    file_storage.save(filepath)

    # Path relative to /static for use in templates via url_for('static', filename=...)
    return f"uploads/logo/{unique_name}"
