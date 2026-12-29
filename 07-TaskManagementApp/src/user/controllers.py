from fastapi import HTTPException
from src.user.dtos import UserSchema
from sqlalchemy.orm import Session
from src.user.models import UserModel
from pwdlib import PasswordHash

# Uses recommended hashing algorithm (Argon2) to hash passwords safely
password_hash = PasswordHash.recommended()

# Converts a plain-text password into a secure one-way hash
def get_password_hash(password):
    return password_hash.hash(password)

# Registers a new user after checking for duplicates and hashing the password
def register(body, db):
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

    return new_user
