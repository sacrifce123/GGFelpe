from app.repositories.users import UsersRepository
from app.schemas.users import UserCreate
from app.models.users import User
from app.repositories.classes import ClassesRepository
from app.core.errors import EmailIsAlreadyTaken, ClassDoesNotExist
from app.services.security import hash_password
from sqlalchemy.ext.asyncio import AsyncSession

async def check_email_is_taken(repo: UsersRepository, email: str) -> bool:
    if await repo.get_by_email(email=email):
        return True
    return False
    
async def register(session: AsyncSession, data: UserCreate) -> User:
    users_repo=UsersRepository(session=session)

    if await check_email_is_taken(repo=users_repo, email=data.email):
        raise EmailIsAlreadyTaken
    
    classes_repo=ClassesRepository(session=session)
    class_ = await classes_repo.get_by_grade_and_letter(grade=data.grade, letter=data.letter)

    if class_ is None:
        raise ClassDoesNotExist
    
    hashed_password = hash_password(data.password)
    return await users_repo.create(
        name=data.name,
        fullname=data.fullname,
        email=data.email,
        hashed_password=hashed_password,
        class_id=class_.id,        
    )