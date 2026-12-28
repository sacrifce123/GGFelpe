from app.repositories.base import BaseRepository
from app.models.users import User
from app.core.errors import EmailIsAlreadyTaken
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

class UsersRepository(BaseRepository):
    async def get_by_email(self, * ,email: str) -> User | None:
        query = select(User).where(User.email == email,)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

    async def get_by_id(self, *, user_id: int) -> User | None:
        query = select(User).where(User.id == user_id,)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

    async def create(
            self,
            *,
            name: str,
            fullname: str,
            email: str,
            hashed_password: str,
            class_id: int
            ) -> User:
        
        user = User(
            name=name,
            fullname=fullname,
            email=email,
            hashed_password=hashed_password,
            class_id=class_id,
        )
        self.session.add(user)

        try:
            await self.session.commit()
        except IntegrityError:
            await self.session.rollback()
            raise EmailIsAlreadyTaken
        return user

    async def update(self, *, data):
        pass

