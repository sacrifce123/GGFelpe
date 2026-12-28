from app.api.deps import SessionDep
from app.schemas.users import UserCreate
from app.services.auth import register
from app.services.security import create_access_token
from app.core.errors import ClassDoesNotExist, EmailIsAlreadyTaken
from app.schemas.users import UserResponse
from fastapi import APIRouter, HTTPException



router = APIRouter()

@router.post(
        "",
        status_code=201,
        response_model=UserResponse,
)
async def register_user(data: UserCreate, session: SessionDep):
    try:
        user = await register(data=data, session=session)
    except EmailIsAlreadyTaken:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system."
        )
    except ClassDoesNotExist:
        raise HTTPException(
            status_code=400,
            detail="Class not found",
        )
    token = create_access_token(user.id, secret_key=, expires_delta=)


    
    