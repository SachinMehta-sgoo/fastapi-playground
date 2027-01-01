from fastapi import HTTPException, status, Request, BackgroundTasks
from src.user.dtos import UserSchema, LoginSchema
from sqlalchemy.orm import Session
from src.user.models import UserModel
from pwdlib import PasswordHash
import jwt
from jwt.exceptions import InvalidTokenError
from src.utils.settings import settings
from datetime import datetime, timedelta, timezone
from src.utils.main import send_email

# Uses recommended hashing algorithm (Argon2) to hash passwords safely
password_hash = PasswordHash.recommended()

# Converts a plain-text password into a secure one-way hash
def get_password_hash(password):
    return password_hash.hash(password)

# Verifies a plain-text password against a stored hash
def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

# Registers a new user after checking for duplicates and hashing the password
async def register(body:UserSchema, db:Session, bg_task:BackgroundTasks):
    # Reject if username is already taken
    is_user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if is_user:
        raise HTTPException(400, detail="Username Already Exists")
    
    # Reject if email is already registered
    is_user = db.query(UserModel).filter(UserModel.email == body.email).first()
    if is_user:
        raise HTTPException(400, detail="Email Already Exists")

    # Reject if mobile number is already registered
    is_user = db.query(UserModel).filter(UserModel.mobile == body.mobile).first()
    if is_user:
        raise HTTPException(400, detail="Mobile Number Already Exists")

    # Hash the plain password before saving it to the database
    hash_password = get_password_hash(body.password)

    # Create user record with hashed password
    new_user = UserModel(
            name = body.name,
            username = body.username,
            hash_password = hash_password,
            email = body.email,
            mobile = body.mobile
    )

    # Save the new user and reload generated fields like id
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # Queue registration confirmation email after the HTTP response is sent
    # await send_email([new_user.email])
    bg_task.add_task(send_email, [new_user.email])
    
    return new_user


# Authenticates a user by username/password and returns a signed JWT token
def login_user(body: LoginSchema, db: Session):
    # Look up the user by username
    user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid User")

    # Verify the plain password against the stored hash
    if not verify_password(body.password, user.hash_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Password")

    # Create a JWT with the user's ID and expiration time
    exp_time = datetime.now(timezone.utc) + timedelta(minutes=settings.EXP_TIME)
    token = jwt.encode({"_id":user.id, "exp": exp_time}, settings.SECRET_KEY, settings.ALGORITHM)

    # print(body)
    return{"token": token}

# Validates the Bearer JWT from request headers and returns the authenticated user
def is_authenticated(request: Request, db:Session):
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
