import logging
# from datetime import datetime, timezone, timedelta
# from fastapi import HTTPException, UploadFile, status
from src.utils.celery import celery_app
from src.repositories.user_repository import UserRepository
from src.utils import redis

logger = logging.getLogger(__name__)


class UserService:
    """Equivalent to NestJS UserService."""

    def __init__(
        self,
        user_repo: UserRepository
    ):
        self.user_repo = user_repo

    async def get_users(self, page: int, page_size: int, search: str) -> dict:
        page = page or 1
        page_size = page_size or 10
        users, total = await self.user_repo.get_users(page_size, page, search)
        user_list = [
            {
                "id": u.id,
                "fullName": u.fullName,
                "email": u.email,
                "phone": u.phone,
                "createdDate": u.createdDate,
                "modifiedDate": u.modifiedDate,
            }
            for u in users
        ]
        # redis.r.set("last_user_list_cache", str(user_list))  # Cache the user list in Redis
        return {
            "data": user_list,
            "totalCount": total,
            "page": page,
            "pageSize": page_size,
            "totalPages": -(-total // page_size),  # ceiling division
        }


    async def send_email_to_user(self,email: str) -> dict:
        add_email_to_queue(email, "Test Email", "test_email.html", {"name": "Test User"})
        return {
            "message": "Email queued"
        }


def add_email_to_queue(
    to_email: str,
    subject: str,
    template: str,
    context: dict,
) -> None:
    """
    Equivalent to NestJS MailService.addEmailToQueue().
    Pushes an email task onto the Celery queue (replaces BullMQ).
    """
    celery_app.send_task(
        "src.utils.tasks.send_email",
        kwargs={
            "to_email": to_email,
            "subject": subject,
            "template": template,
            "context": context,
        },
    )
    logger.debug(f"Email queued → {to_email} | subject: {subject}")

