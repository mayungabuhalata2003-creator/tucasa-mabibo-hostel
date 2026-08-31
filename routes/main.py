from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user

from extensions import db
from models import Member, Announcement, ContactMessage
from forms import ContactForm
from bible_verses import get_daily_verse

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def landing():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    return render_template("landing.html")


@main_bp.route("/dashboard")
@login_required
def dashboard():
    verse = get_daily_verse()
    total_members = Member.query.count()
    upcoming_events = 3  # static placeholder count, shown on Matukio page
    recent_announcements = Announcement.query.order_by(Announcement.tarehe.desc()).limit(5).all()

    return render_template(
        "dashboard.html",
        verse=verse,
        total_members=total_members,
        upcoming_events=upcoming_events,
        recent_announcements=recent_announcements,
    )


@main_bp.route("/kuhusu-tucasa")
@login_required
def about():
    return render_template("pages/about.html")


@main_bp.route("/uongozi")
@login_required
def leadership():
    leaders = [
        {"jina": "John Mushi", "wadhifa": "Mwenyekiti (Chairperson)"},
        {"jina": "Grace Mrema", "wadhifa": "Makamu Mwenyekiti (Vice Chair)"},
        {"jina": "Emmanuel Kessy", "wadhifa": "Katibu (Secretary)"},
        {"jina": "Rebecca Shirima", "wadhifa": "Mweka Hazina (Treasurer)"},
        {"jina": "Daniel Mtei", "wadhifa": "Kiongozi wa Ibada (Worship Leader)"},
        {"jina": "Faith Ngowi", "wadhifa": "Kiongozi wa Injili (Evangelism Leader)"},
    ]
    return render_template("pages/leadership.html", leaders=leaders)


@main_bp.route("/library")
@login_required
def library():
    documents = [
        {"jina": "Mwongozo wa Mwanachama Mpya", "aina": "PDF", "ukubwa": "1.2 MB"},
        {"jina": "Ratiba ya Wiki ya Maombi", "aina": "PDF", "ukubwa": "450 KB"},
        {"jina": "Katiba ya TUCASA", "aina": "PDF", "ukubwa": "2.1 MB"},
        {"jina": "Nyimbo za Ibada 2026", "aina": "PDF", "ukubwa": "3.4 MB"},
    ]
    return render_template("pages/library.html", documents=documents)


@main_bp.route("/matukio-na-picha")
@login_required
def events():
    events_list = [
        {"jina": "Week of Prayer", "tarehe": "Septemba 2026", "maelezo": "Wiki ya maombi ya pamoja Mabibo Hostel."},
        {"jina": "Youth Congress", "tarehe": "Desemba 2026", "maelezo": "Mkutano mkuu wa vijana wa Adventist."},
        {"jina": "Evangelism Outreach", "tarehe": "Oktoba 2026", "maelezo": "Huduma ya uinjilisti mtaa wa Mabibo."},
    ]
    return render_template("pages/events.html", events=events_list)


@main_bp.route("/machapisho")
@login_required
def publications():
    publications_list = [
        {"kichwa": "Umuhimu wa Sala Maishani", "mwandishi": "Pr. J. Mwakasege"},
        {"kichwa": "Ujana na Imani", "mwandishi": "Grace Mrema"},
        {"kichwa": "Maisha ya Kikristo Chuoni", "mwandishi": "Emmanuel Kessy"},
    ]
    return render_template("pages/publications.html", publications=publications_list)


@main_bp.route("/matangazo")
@login_required
def announcements():
    all_announcements = Announcement.query.order_by(Announcement.tarehe.desc()).all()
    return render_template("pages/announcements.html", announcements=all_announcements)


@main_bp.route("/ratiba-za-ibada")
@login_required
def worship():
    schedule = [
        {"siku": "Ijumaa", "muda": "18:00 - 19:30", "shughuli": "Maandalio ya Sabato (Friday Vespers)"},
        {"siku": "Jumamosi Asubuhi", "muda": "08:00 - 12:00", "shughuli": "Ibada Kuu ya Sabato"},
        {"siku": "Jumamosi Mchana", "muda": "15:00 - 17:00", "shughuli": "AY / Vijana"},
        {"siku": "Jumatano", "muda": "18:30 - 19:30", "shughuli": "Maombi ya Kati ya Wiki"},
    ]
    return render_template("pages/worship.html", schedule=schedule)


@main_bp.route("/wasiliana-nasi", methods=["GET", "POST"])
@login_required
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        message = ContactMessage(
            jina=form.jina.data.strip(),
            email=form.email.data.lower().strip(),
            ujumbe=form.ujumbe.data.strip(),
        )
        db.session.add(message)
        db.session.commit()
        flash("Ujumbe wako umetumwa. Asante!", "success")
        return redirect(url_for("main.contact"))

    return render_template("pages/contact.html", form=form)
