from fastapi import FastAPI
from fastapi import Depends
from fastapi import HTTPException

from sqlmodel import SQLModel
from sqlmodel import Session

from database import engine
from database import get_session

from schemas import (
    RegisterUser,
    LoginUser
)

from dependencies import (
    get_user_service
)

from services.user_service import (
    UserService
)

app = FastAPI()

@app.on_event("startup")
def startup():

    SQLModel.metadata.create_all(
        engine
    )

@app.post("/register")
def register(
    user: RegisterUser,
    session: Session = Depends(
        get_session
    ),
    user_service: UserService = Depends(
        get_user_service
    )
):

    try:

        result = user_service.register(
            user,
            session
        )

        return {
            "message":
            "User Registered",
            "id": result.id
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

@app.post("/login")
def login(
    user: LoginUser,
    session: Session = Depends(
        get_session
    ),
    user_service: UserService = Depends(
        get_user_service
    )
):

    token = user_service.login(
        user,
        session
    )

    if not token:

        raise HTTPException(
            status_code=401,
            detail="Invalid Credentials"
        )

    return {
        "access_token": token,
        "token_type": "bearer"
    }
    