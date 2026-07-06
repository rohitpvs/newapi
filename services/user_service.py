from sqlmodel import Session, select

from models import User
from security import (
    hash_password,
    verify_password,
    create_access_token
)

class UserService:

    def register(self, data, session: Session):

        user = session.exec(
            select(User)
            .where(User.email == data.email)
        ).first()

        if user:
            raise Exception(
                "Email already registered"
            )

        if len(data.password.encode("utf-8")) > 72:
            raise Exception(
                "Password cannot exceed 72 bytes"
            )

        new_user = User(
            name=data.name,
            email=data.email,
            hashed_password=hash_password(
                data.password
            )
        )

        session.add(new_user)
        session.commit()
        session.refresh(new_user)

        return new_user

    def login(self, data, session: Session):

        user = session.exec(
            select(User)
            .where(User.email == data.email)
        ).first()

        if not user:
            return None

        if not verify_password(
            data.password,
            user.hashed_password
        ):
            return None

        return create_access_token(
            {"sub": user.email}
        )