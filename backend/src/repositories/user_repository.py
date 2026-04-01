from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_
from sqlalchemy import func
from src.models.user import User


class UserRepository:
    """Equivalent to NestJS UserRepository."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def find_by_email(self, email: str) -> Optional[User]:
        print(f"Finding user by email: {email}")
        result = await self.db.execute(
            select(User)
            .where(User.email == email, User.isDeleted == False)
        )
        return result.scalar_one_or_none()

    async def find_by_id(self, user_id: str) -> Optional[User]:
        result = await self.db.execute(
            select(User)
            
            .where(User.id == user_id, User.isDeleted == False)
        )
        return result.scalar_one_or_none()

    async def save(self, user: User) -> User:
        self.db.add(user)
        await self.db.flush()
        await self.db.refresh(user)
        return user

    async def get_users(
        self, page_size: int, page: int, search: Optional[str]
    ) -> tuple[list[User], int]:

        # base_query = (
        #     select(User)
        #     .where(User.isDeleted == False, User.role != UserRole.admin)
        # )

        base_query = (
            select(User)
            .where(User.isDeleted == False)
        )
        count_query = (
            select(func.count())
            .select_from(User)
            .where(User.isDeleted == False)
        )

        if search:
            pattern = f"%{search}%"
            search_filter = or_(
                User.fullName.ilike(pattern),
                User.email.ilike(pattern),
                User.phone.ilike(pattern),
            )
            base_query = base_query.where(search_filter)
            count_query = count_query.where(search_filter)

        total_result = await self.db.execute(count_query)
        total = total_result.scalar_one()

        offset = page_size * (page - 1)
        users_result = await self.db.execute(
            base_query.order_by(User.id.desc()).offset(offset).limit(page_size)
        )
        users = list(users_result.scalars().all())
        return users, total
