from urllib.parse import quote

from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    flash,
    request,
    current_app,
)
from flask_login import login_required

from extensions import db
from models import Member, Announcement, ContactMessage, Setting
from forms import AnnouncementForm, LogoUploadForm, WhatsAppBroadcastForm, SettingsForm
from utils import admin_required, save_logo_file

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/")
@login_required
@admin_required
def dashboard():
    total_members = Member.query.count()
    recent_members = Member.query.order_by(Member.tarehe.desc()).limit(5).all()
    total_announcements = Announcement.query.count()
    total_messages = ContactMessage.query.count()
    return render_template(
        "admin/dashboard.html",
        total_members=total_members,
        recent_members=recent_members,
        total_announcements=total_announcements,
        total_messages=total_messages,
    )


# ---------- Members management ----------
@admin_bp.route("/wanachama")
@login_required
@admin_required
def members():
    search = request.args.get("q", "").strip()
    query = Member.query
    if search:
        like = f"%{search}%"
        query = query.filter(
            db.or_(
                Member.jina.ilike(like),
                Member.email.ilike(like),
                Member.hostel.ilike(like),
                Member.kozi.ilike(like),
            )
        )
    all_members = query.order_by(Member.tarehe.desc()).all()
    return render_template("admin/members.html", members=all_members, search=search)


@admin_bp.route("/wanachama/<int:member_id>/futa", methods=["POST"])
@login_required
@admin_required
def delete_member(member_id):
    member = Member.query.get_or_404(member_id)
    db.session.delete(member)
    db.session.commit()
    flash(f"Mwanachama {member.jina} amefutwa.", "info")
    return redirect(url_for("admin.members"))


# ---------- Announcements management ----------
@admin_bp.route("/matangazo", methods=["GET", "POST"])
@login_required
@admin_required
def announcements():
    form = AnnouncementForm()
    if form.validate_on_submit():
        announcement = Announcement(title=form.title.data.strip(), content=form.content.data.strip())
        db.session.add(announcement)
        db.session.commit()
        flash("Tangazo limeongezwa.", "success")
        return redirect(url_for("admin.announcements"))

    all_announcements = Announcement.query.order_by(Announcement.tarehe.desc()).all()
    return render_template("admin/announcements.html", form=form, announcements=all_announcements)


@admin_bp.route("/matangazo/<int:announcement_id>/futa", methods=["POST"])
@login_required
@admin_required
def delete_announcement(announcement_id):
    announcement = Announcement.query.get_or_404(announcement_id)
    db.session.delete(announcement)
    db.session.commit()
    flash("Tangazo limefutwa.", "info")
    return redirect(url_for("admin.announcements"))


# ---------- Logo upload ----------
@admin_bp.route("/nembo", methods=["GET", "POST"])
@login_required
@admin_required
def logo():
    form = LogoUploadForm()
    current_logo = Setting.get("logo_path")

    if form.validate_on_submit():
        if form.logo.data:
            relative_path = save_logo_file(form.logo.data)
            if relative_path:
                Setting.set("logo_path", relative_path)
                flash("Nembo (logo) imepakiwa kwa mafanikio.", "success")
            else:
                flash("Faili haikubaliki. Tumia PNG, JPG, JPEG, GIF au WEBP pekee.", "danger")
        return redirect(url_for("admin.logo"))

    return render_template("admin/logo.html", form=form, current_logo=current_logo)


# ---------- WhatsApp broadcast ----------
@admin_bp.route("/whatsapp", methods=["GET", "POST"])
@login_required
@admin_required
def whatsapp():
    form = WhatsAppBroadcastForm()
    links = []

    if form.validate_on_submit():
        message_text = form.message.data.strip()
        eligible_members = Member.query.filter(
            Member.kukubali_whatsapp.is_(True), Member.simu.isnot(None), Member.simu != ""
        ).all()

        for m in eligible_members:
            phone = "".join(ch for ch in m.simu if ch.isdigit() or ch == "+")
            # Normalize Tanzanian numbers: convert leading 0 to 255
            if phone.startswith("0"):
                phone = "255" + phone[1:]
            elif phone.startswith("+"):
                phone = phone[1:]
            encoded_message = quote(message_text)
            wa_link = f"https://wa.me/{phone}?text={encoded_message}"
            links.append({"jina": m.jina, "simu": m.simu, "link": wa_link})

        if not links:
            flash("Hakuna wanachama waliokubali kupokea ujumbe wa WhatsApp.", "warning")

    return render_template("admin/whatsapp.html", form=form, links=links)


# ---------- Contact messages ----------
@admin_bp.route("/ujumbe")
@login_required
@admin_required
def messages():
    all_messages = ContactMessage.query.order_by(ContactMessage.tarehe.desc()).all()
    return render_template("admin/messages.html", messages=all_messages)


# ---------- General settings (WhatsApp group link) ----------
@admin_bp.route("/mipangilio", methods=["GET", "POST"])
@login_required
@admin_required
def settings():
    form = SettingsForm()
    if form.validate_on_submit():
        if form.whatsapp_link.data:
            Setting.set("whatsapp_link", form.whatsapp_link.data.strip())
            flash("Mipangilio imehifadhiwa.", "success")
        return redirect(url_for("admin.settings"))

    form.whatsapp_link.data = Setting.get("whatsapp_link", current_app.config["WHATSAPP_GROUP_LINK"])
    return render_template("admin/settings.html", form=form)
