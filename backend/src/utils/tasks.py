import logging
import aiosmtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from src.utils.celery import celery_app
from src.utils.config import settings
from src.utils.common_utils import generate_template

logger = logging.getLogger(__name__)


@celery_app.task(name="src.utils.tasks.send_email", bind=True, max_retries=3)
def send_email(self, to_email: str, subject: str, template: str, context: dict):
    import asyncio

    async def _send():
        logger.info(f"Attempting email → {to_email} | host={settings.EMAIL_HOST}:{settings.EMAIL_PORT}")

        html_body = await generate_template(template, context)
        if not html_body:
            raise ValueError(f"Template '{template}' rendered empty")

        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"]    = settings.EMAIL_FROM
        msg["To"]      = to_email
        msg.attach(MIMEText(html_body, "html"))

        await aiosmtplib.send(
            msg,
            hostname=settings.EMAIL_HOST,
            port=int(settings.EMAIL_PORT),   # ensure it's int, not string
            username=settings.EMAIL_HOST_USER,
            password=settings.EMAIL_HOST_PASSWORD,
            start_tls=True,
        )
        logger.info(f"Email sent successfully → {to_email}")

    try:
        asyncio.run(_send())
    except Exception as exc:
        logger.error(f"Email task failed (attempt {self.request.retries + 1}/3): {exc}")
        raise self.retry(exc=exc, countdown=60)