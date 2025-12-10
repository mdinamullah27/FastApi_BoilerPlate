from app.worker.celery_app import celery_app
from app.services.email_service import email_service
import asyncio

@celery_app.task(acks_late=True)
def send_email_task(email_to: str, subject: str, html_content: str):
    # Celery tasks are synchronous by default, but our service is async.
    # We can run it in an event loop.
    loop = asyncio.get_event_loop()
    loop.run_until_complete(email_service.send_email(email_to, subject, html_content))
    return f"Email sent to {email_to}"
