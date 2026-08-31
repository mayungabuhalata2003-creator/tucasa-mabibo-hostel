from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import (
    StringField,
    PasswordField,
    BooleanField,
    TextAreaField,
    SelectField,
    SubmitField,
)
from wtforms.validators import DataRequired, Email, Length, EqualTo, Optional


class SignupForm(FlaskForm):
    jina = StringField("Jina Kamili", validators=[DataRequired(), Length(min=2, max=150)])
    email = StringField("Barua Pepe", validators=[DataRequired(), Email()])
    password = PasswordField(
        "Nywila", validators=[DataRequired(), Length(min=6, message="Nywila iwe na herufi 6 au zaidi")]
    )
    confirm_password = PasswordField(
        "Thibitisha Nywila",
        validators=[DataRequired(), EqualTo("password", message="Nywila hazifanani")],
    )
    submit = SubmitField("Jisajili")


class LoginForm(FlaskForm):
    email = StringField("Barua Pepe", validators=[DataRequired(), Email()])
    password = PasswordField("Nywila", validators=[DataRequired()])
    submit = SubmitField("Ingia")


class MemberRegistrationForm(FlaskForm):
    jina = StringField("Jina Kamili", validators=[DataRequired(), Length(min=2, max=150)])
    jinsia = SelectField(
        "Jinsia", choices=[("Me", "Me (Male)"), ("Ke", "Ke (Female)")], validators=[DataRequired()]
    )
    mwaka = SelectField(
        "Mwaka wa Masomo",
        choices=[
            ("Mwaka wa 1", "Mwaka wa 1"),
            ("Mwaka wa 2", "Mwaka wa 2"),
            ("Mwaka wa 3", "Mwaka wa 3"),
            ("Mwaka wa 4", "Mwaka wa 4"),
            ("Uzamili/PhD", "Uzamili/PhD"),
        ],
        validators=[DataRequired()],
    )
    kozi = StringField("Kozi", validators=[DataRequired(), Length(max=150)])
    simu = StringField("Namba ya Simu", validators=[DataRequired(), Length(min=9, max=20)])
    email = StringField("Barua Pepe", validators=[DataRequired(), Email()])
    hostel = StringField("Hostel", validators=[DataRequired(), Length(max=100)])
    vipaji = TextAreaField("Vipaji", validators=[Optional(), Length(max=255)])
    kukubali_whatsapp = BooleanField("Nakubali kupokea ujumbe wa WhatsApp")
    submit = SubmitField("Sajili")


class AnnouncementForm(FlaskForm):
    title = StringField("Kichwa cha Habari", validators=[DataRequired(), Length(max=200)])
    content = TextAreaField("Maudhui", validators=[DataRequired()])
    submit = SubmitField("Hifadhi")


class ContactForm(FlaskForm):
    jina = StringField("Jina Kamili", validators=[DataRequired(), Length(max=150)])
    email = StringField("Barua Pepe", validators=[DataRequired(), Email()])
    ujumbe = TextAreaField("Ujumbe", validators=[DataRequired()])
    submit = SubmitField("Tuma Ujumbe")


class LogoUploadForm(FlaskForm):
    logo = FileField(
        "Chagua Nembo (Logo)",
        validators=[FileAllowed(["png", "jpg", "jpeg", "gif", "webp"], "Picha pekee zinaruhusiwa!")],
    )
    submit = SubmitField("Pakia Nembo")


class WhatsAppBroadcastForm(FlaskForm):
    message = TextAreaField("Andika Ujumbe", validators=[DataRequired()])
    submit = SubmitField("Tengeneza Viungo vya WhatsApp")


class SettingsForm(FlaskForm):
    whatsapp_link = StringField("Kiungo cha Kikundi cha WhatsApp", validators=[Optional(), Length(max=500)])
    submit = SubmitField("Hifadhi Mipangilio")
