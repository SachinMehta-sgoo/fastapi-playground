from fastapi import HTTPException, status, Depends, Request
from src.utils.settings import settings
from sqlalchemy.orm import Session
from jwt.exceptions import InvalidTokenError
from src.user.models import UserModel
import jwt
from src.utils.db import get_db
from datetime import datetime, timedelta, timezone

# FastAPI dependency that validates the Bearer JWT header and returns the authenticated user
def is_authenticated(request: Request, db:Session = Depends(get_db)):
    try:
        # Extract the token from the Authorization header (e.g. "Bearer <token>")
        token = request.headers.get("authorization")
        if not token:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")
        token = token.split(" ")[-1]

        # Decode and verify the token signature using the secret key and algorithm
        data = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])

        user_id = data.get("_id")
        exp_time = data.get("exp")

        # Ensure the token has not expired
        current_time = datetime.now(timezone.utc).timestamp()

        if current_time > exp_time:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")

        # Confirm the user still exists in the database
        user = db.query(UserModel).filter(UserModel.id == user_id).first()
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")
        
        return user
    except InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")