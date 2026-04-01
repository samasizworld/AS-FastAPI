from src.schemas.user_schema import SendEmailSchema
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from src.utils.database import get_db
from src.repositories.user_repository import UserRepository
from src.services.user_service import UserService


router = APIRouter()



def _get_user_service(db: AsyncSession = Depends(get_db)) -> UserService:
    return UserService(UserRepository(db))


@router.get("")
async def list_users(
    page: int = Query(1),
    page_size: int = Query(10),
    search: str = Query(..., description="Enter search string"),
    service: UserService = Depends(_get_user_service),
):
    """Equivalent to UserController.listUsers() — admin only."""
    return await service.get_users(page, page_size, search)


@router.post("/send-email")
async def _send_email_router(
    emailBody: SendEmailSchema,
    service: UserService = Depends(_get_user_service),
):
    return await service.send_email_to_user(emailBody.email)
