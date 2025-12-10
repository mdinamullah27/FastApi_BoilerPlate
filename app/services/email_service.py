import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List, Optional
from app.core.config import settings

class EmailService:
    def __init__(self):
        self.smtp_server = settings.SMTP_SERVER if hasattr(settings, 'SMTP_SERVER') else "smtp.gmail.com"
        self.smtp_port = settings.SMTP_PORT if hasattr(settings, 'SMTP_PORT') else 587
        self.smtp_user = settings.SMTP_USER if hasattr(settings, 'SMTP_USER') else "user@example.com"
        self.smtp_password = settings.SMTP_PASSWORD if hasattr(settings, 'SMTP_PASSWORD') else "password"
        self.emails_enabled = settings.EMAILS_ENABLED if hasattr(settings, 'EMAILS_ENABLED') else False

    async def send_email(self, email_to: str, subject: str, html_content: str):
        if not self.emails_enabled:
            print(f"Email service disabled. Would have sent email to {email_to} with subject {subject}")
            return

        message = MIMEMultipart("alternative")
        message["Subject"] = subject
        message["From"] = self.smtp_user
        message["To"] = email_to

        part = MIMEText(html_content, "html")
        message.attach(part)

        try:
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.smtp_user, self.smtp_password)
                server.sendmail(self.smtp_user, email_to, message.as_string())
        except Exception as e:
            print(f"Failed to send email: {e}")

email_service = EmailService()
