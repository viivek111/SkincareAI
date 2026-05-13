# email_utils.py - Email sending utility using Gmail SMTP
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import threading

# ─── CONFIGURE YOUR GMAIL CREDENTIALS HERE ───
# Use a Gmail App Password (not your regular password)
# Steps: Google Account > Security > 2-Step Verification > App Passwords
SENDER_EMAIL = "abornevivek@gmail.com"      # <-- Your Gmail address
SENDER_PASSWORD = "qlwi hwkj jlgw pqns"    # <-- Your Gmail App Password (16 chars, no spaces needed)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587


def _send_email_thread(to_email, subject, html_body):
    """Internal: sends email in a background thread so it doesn't block the request."""
    try:
        msg = MIMEMultipart("alternative")
        msg["From"] = f"DermaScan AI <{SENDER_EMAIL}>"
        msg["To"] = to_email
        msg["Subject"] = subject
        msg.attach(MIMEText(html_body, "html", "utf-8"))

        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT, timeout=10) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, to_email, msg.as_string())
        print(f"[EMAIL SENT] To: {to_email} | Subject: {subject}")
    except Exception as e:
        print(f"[EMAIL ERROR] To: {to_email} | Error: {e}")


def send_email(to_email, subject, html_body):
    """Send email in background thread (non-blocking)."""
    t = threading.Thread(target=_send_email_thread, args=(to_email, subject, html_body))
    t.daemon = True
    t.start()


# ─────────────────────────────────────────────
# EMAIL TEMPLATES
# ─────────────────────────────────────────────

def _base_template(content):
    """Wrap content in a styled email template."""
    return f"""
    <html>
    <body style="margin:0; padding:0; background:#F1F5F9; font-family: 'Segoe UI', Arial, sans-serif;">
        <div style="max-width:600px; margin:20px auto; background:white; border-radius:12px; overflow:hidden; box-shadow:0 4px 20px rgba(0,0,0,0.08);">
            <!-- Header -->
            <div style="background:linear-gradient(135deg, #0A1628, #0E2A4E); padding:28px 32px; text-align:center;">
                <h1 style="color:white; margin:0; font-size:24px; letter-spacing:1px;">
                    <span style="color:#2DD4BF;">Derma</span>Scan AI
                </h1>
                <p style="color:rgba(255,255,255,0.6); margin:6px 0 0; font-size:13px;">AI-Powered Skin Disease Detection</p>
            </div>
            <!-- Body -->
            <div style="padding:32px;">
                {content}
            </div>
            <!-- Footer -->
            <div style="background:#F8FAFC; padding:20px 32px; text-align:center; border-top:1px solid #E2E8F0;">
                <p style="color:#94A3B8; font-size:12px; margin:0;">
                    This is an automated email from DermaScan AI. Please do not reply directly.
                </p>
            </div>
        </div>
    </body>
    </html>
    """


# ── 1. Registration Welcome Email ──
def send_registration_email(user_email, user_name):
    """Send welcome email when a new user registers."""
    content = f"""
        <h2 style="color:#0A1628; margin:0 0 16px;">Welcome to DermaScan AI!</h2>
        <p style="color:#475569; font-size:15px; line-height:1.7;">
            Dear <strong>{user_name}</strong>,
        </p>
        <p style="color:#475569; font-size:15px; line-height:1.7;">
            Your account has been successfully created. You can now use our AI-powered skin disease detection system.
        </p>
        <div style="background:#F0FDFA; border:1px solid #99F6E4; border-radius:8px; padding:16px; margin:20px 0;">
            <p style="margin:0; color:#0D9488; font-size:14px; font-weight:600;">Your Account Details:</p>
            <p style="margin:8px 0 0; color:#475569; font-size:14px;">
                Email: <strong>{user_email}</strong><br>
                Name: <strong>{user_name}</strong>
            </p>
        </div>
        <p style="color:#475569; font-size:15px; line-height:1.7;">
            <strong>What you can do:</strong>
        </p>
        <ul style="color:#475569; font-size:14px; line-height:2;">
            <li>Upload skin images for AI analysis</li>
            <li>Get personalised medicine recommendations</li>
            <li>Book appointments with specialist doctors</li>
            <li>Track your scan history</li>
        </ul>
        <div style="text-align:center; margin:28px 0 12px;">
            <a href="http://127.0.0.1:5000/login" style="background:linear-gradient(135deg,#0891B2,#10B981); color:white; padding:12px 32px; border-radius:8px; text-decoration:none; font-weight:600; font-size:15px;">
                Login to Your Account
            </a>
        </div>
    """
    send_email(user_email, "Welcome to DermaScan AI - Account Created!", _base_template(content))


# ── 1b. Login Notification Email ──
def send_login_email(user_email, user_name):
    """Send login notification email when a patient logs in."""
    from datetime import datetime
    login_time = datetime.now().strftime('%d %B %Y, %I:%M %p')
    content = f"""
        <h2 style="color:#0A1628; margin:0 0 16px;">Login Notification</h2>
        <p style="color:#475569; font-size:15px; line-height:1.7;">
            Dear <strong>{user_name}</strong>,
        </p>
        <p style="color:#475569; font-size:15px; line-height:1.7;">
            You have successfully logged in to your DermaScan AI account.
        </p>
        <div style="background:#F0FDFA; border:1px solid #99F6E4; border-radius:8px; padding:16px; margin:20px 0;">
            <table style="width:100%; font-size:14px; color:#475569; border-collapse:collapse;">
                <tr><td style="padding:6px 0; font-weight:600; width:120px;">Account:</td><td>{user_email}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Login Time:</td><td>{login_time}</td></tr>
            </table>
        </div>
        <div style="background:#FFFBEB; border:1px solid #FDE68A; border-radius:8px; padding:16px; margin:20px 0;">
            <p style="margin:0; color:#92400E; font-size:13px;">
                <strong>Security Notice:</strong> If this was not you, please change your password immediately.
            </p>
        </div>
        <div style="text-align:center; margin:28px 0 12px;">
            <a href="http://127.0.0.1:5000/client/dashboard" style="background:linear-gradient(135deg,#0891B2,#10B981); color:white; padding:12px 32px; border-radius:8px; text-decoration:none; font-weight:600; font-size:15px;">
                Go to Dashboard
            </a>
        </div>
    """
    send_email(user_email, "Login Alert - DermaScan AI", _base_template(content))


# ── 2. Appointment Booked - Email to PATIENT ──
def send_appointment_booked_patient(patient_email, patient_name, doctor_name, doctor_spec, doctor_hospital, date, time, visit_type, reason):
    """Send appointment booking confirmation to patient (status: Pending)."""
    content = f"""
        <h2 style="color:#0A1628; margin:0 0 16px;">Appointment Request Sent</h2>
        <p style="color:#475569; font-size:15px; line-height:1.7;">
            Dear <strong>{patient_name}</strong>,
        </p>
        <p style="color:#475569; font-size:15px; line-height:1.7;">
            Your appointment request has been submitted. The doctor will review and confirm shortly.
        </p>
        <div style="background:#FFFBEB; border:1px solid #FDE68A; border-radius:8px; padding:16px; margin:20px 0;">
            <p style="margin:0; color:#92400E; font-size:14px; font-weight:600;">
                Status: PENDING - Awaiting Doctor Confirmation
            </p>
        </div>
        <div style="background:#F8FAFC; border:1px solid #E2E8F0; border-radius:8px; padding:16px; margin:20px 0;">
            <table style="width:100%; font-size:14px; color:#475569; border-collapse:collapse;">
                <tr><td style="padding:6px 0; font-weight:600; width:120px;">Doctor:</td><td>{doctor_name}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Specialization:</td><td>{doctor_spec}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Hospital:</td><td>{doctor_hospital}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Date:</td><td>{date}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Time:</td><td>{time}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Visit Type:</td><td>{visit_type}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Reason:</td><td>{reason}</td></tr>
            </table>
        </div>
        <p style="color:#475569; font-size:13px; line-height:1.7;">
            You will receive another email once the doctor confirms or declines your appointment.
        </p>
    """
    send_email(patient_email, f"Appointment Request Sent - {doctor_name}", _base_template(content))


# ── 3. Appointment Booked - Email to DOCTOR ──
def send_appointment_booked_doctor(doctor_email, doctor_name, patient_name, patient_email_addr, patient_phone, date, time, visit_type, reason, notes):
    """Notify doctor about new appointment request."""
    notes_row = f'<tr><td style="padding:6px 0; font-weight:600;">Notes:</td><td>{notes}</td></tr>' if notes else ''
    content = f"""
        <h2 style="color:#0A1628; margin:0 0 16px;">New Appointment Request</h2>
        <p style="color:#475569; font-size:15px; line-height:1.7;">
            Dear <strong>Dr. {doctor_name.replace('Dr. ', '')}</strong>,
        </p>
        <p style="color:#475569; font-size:15px; line-height:1.7;">
            You have received a new appointment request. Please log in to your dashboard to accept or decline.
        </p>
        <div style="background:#EFF6FF; border:1px solid #BFDBFE; border-radius:8px; padding:16px; margin:20px 0;">
            <p style="margin:0; color:#1E40AF; font-size:14px; font-weight:600;">
                Action Required: Accept or Decline
            </p>
        </div>
        <div style="background:#F8FAFC; border:1px solid #E2E8F0; border-radius:8px; padding:16px; margin:20px 0;">
            <table style="width:100%; font-size:14px; color:#475569; border-collapse:collapse;">
                <tr><td style="padding:6px 0; font-weight:600; width:120px;">Patient:</td><td>{patient_name}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Email:</td><td>{patient_email_addr}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Phone:</td><td>{patient_phone}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Date:</td><td>{date}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Time:</td><td>{time}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Visit Type:</td><td>{visit_type}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Reason:</td><td>{reason}</td></tr>
                {notes_row}
            </table>
        </div>
        <div style="text-align:center; margin:28px 0 12px;">
            <a href="http://127.0.0.1:5000/login" style="background:linear-gradient(135deg,#0891B2,#10B981); color:white; padding:12px 32px; border-radius:8px; text-decoration:none; font-weight:600; font-size:15px;">
                Open Doctor Dashboard
            </a>
        </div>
    """
    send_email(doctor_email, f"New Appointment Request from {patient_name}", _base_template(content))


# ── 4. Appointment CONFIRMED - Email to PATIENT ──
def send_appointment_confirmed(patient_email, patient_name, doctor_name, doctor_spec, doctor_hospital, doctor_phone, date, time, visit_type):
    """Notify patient that their appointment is confirmed."""
    content = f"""
        <h2 style="color:#0A1628; margin:0 0 16px;">Appointment Confirmed!</h2>
        <p style="color:#475569; font-size:15px; line-height:1.7;">
            Dear <strong>{patient_name}</strong>,
        </p>
        <p style="color:#475569; font-size:15px; line-height:1.7;">
            Great news! Your appointment has been <strong>confirmed</strong> by the doctor.
        </p>
        <div style="background:#F0FDF4; border:1px solid #86EFAC; border-radius:8px; padding:16px; margin:20px 0;">
            <p style="margin:0; color:#166534; font-size:14px; font-weight:600;">
                Status: CONFIRMED
            </p>
        </div>
        <div style="background:#F8FAFC; border:1px solid #E2E8F0; border-radius:8px; padding:16px; margin:20px 0;">
            <table style="width:100%; font-size:14px; color:#475569; border-collapse:collapse;">
                <tr><td style="padding:6px 0; font-weight:600; width:120px;">Doctor:</td><td>{doctor_name}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Specialization:</td><td>{doctor_spec}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Hospital:</td><td>{doctor_hospital}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Contact:</td><td>{doctor_phone}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Date:</td><td>{date}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Time:</td><td>{time}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Visit Type:</td><td>{visit_type}</td></tr>
            </table>
        </div>
        <p style="color:#475569; font-size:14px; line-height:1.7;">
            <strong>Please arrive 10 minutes early.</strong> Carry your scan reports and any previous prescriptions.
        </p>
    """
    send_email(patient_email, f"Appointment Confirmed - {doctor_name}", _base_template(content))


# ── 5. Appointment DECLINED - Email to PATIENT ──
def send_appointment_rejected(patient_email, patient_name, doctor_name, date, time):
    """Notify patient that their appointment was declined."""
    content = f"""
        <h2 style="color:#0A1628; margin:0 0 16px;">Appointment Update</h2>
        <p style="color:#475569; font-size:15px; line-height:1.7;">
            Dear <strong>{patient_name}</strong>,
        </p>
        <p style="color:#475569; font-size:15px; line-height:1.7;">
            Unfortunately, your appointment request has been <strong>declined</strong> by the doctor.
        </p>
        <div style="background:#FEF2F2; border:1px solid #FECACA; border-radius:8px; padding:16px; margin:20px 0;">
            <p style="margin:0; color:#991B1B; font-size:14px; font-weight:600;">
                Status: DECLINED
            </p>
        </div>
        <div style="background:#F8FAFC; border:1px solid #E2E8F0; border-radius:8px; padding:16px; margin:20px 0;">
            <table style="width:100%; font-size:14px; color:#475569; border-collapse:collapse;">
                <tr><td style="padding:6px 0; font-weight:600; width:120px;">Doctor:</td><td>{doctor_name}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Date:</td><td>{date}</td></tr>
                <tr><td style="padding:6px 0; font-weight:600;">Time:</td><td>{time}</td></tr>
            </table>
        </div>
        <p style="color:#475569; font-size:15px; line-height:1.7;">
            The doctor may be unavailable at the requested time. You can:
        </p>
        <ul style="color:#475569; font-size:14px; line-height:2;">
            <li>Try booking a different date/time with the same doctor</li>
            <li>Book with another available doctor</li>
        </ul>
        <div style="text-align:center; margin:28px 0 12px;">
            <a href="http://127.0.0.1:5000/doctors" style="background:linear-gradient(135deg,#0891B2,#10B981); color:white; padding:12px 32px; border-radius:8px; text-decoration:none; font-weight:600; font-size:15px;">
                View Other Doctors
            </a>
        </div>
    """
    send_email(patient_email, f"Appointment Declined - {doctor_name}", _base_template(content))
