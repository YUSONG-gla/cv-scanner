from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlalchemy.orm import Session
from app.core.config import settings
from app.core.database import get_db
from app.models.entities import User
oauth2_scheme=OAuth2PasswordBearer(tokenUrl='/api/auth/login')
def get_current_user(token: str=Depends(oauth2_scheme), db: Session=Depends(get_db)):
    try: user_id=int(jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm]).get('sub'))
    except (JWTError, TypeError, ValueError): raise HTTPException(status_code=401, detail='Invalid token')
    user=db.get(User, user_id)
    if not user: raise HTTPException(status_code=401, detail='User not found')
    return user
