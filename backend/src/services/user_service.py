import logging
# from datetime import datetime, timezone, timedelta
# from fastapi import HTTPException, UploadFile, status
from src.repositories.user_repository import UserRepository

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
        return {
            "data": user_list,
            "totalCount": total,
            "page": page,
            "pageSize": page_size,
            "totalPages": -(-total // page_size),  # ceiling division
        }
