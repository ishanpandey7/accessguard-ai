from fastapi import Depends
from fastapi import HTTPException

from fastapi.security import OAuth2PasswordBearer

from jose import jwt
from jose import JWTError

from app.core.config import SECRET_KEY

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)

ALGORITHM = "HS256"


def get_current_user(
    token: str = Depends(oauth2_scheme)
):

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("user_id")

        if user_id is None:

            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        return {
            "user_id": user_id
        }

    except JWTError:

        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )
