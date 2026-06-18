from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import verify_password, create_access_token
from app.models.entities import User
from app.schemas.dto import LoginRequest, TokenResponse
router=APIRouter(prefix='/auth', tags=['auth'])
@router.post('/login', response_model=TokenResponse)
def login(data: LoginRequest, db: Session=Depends(get_db)):
    user=db.query(User).filter(User.email==data.email).first()
    if not user: raise HTTPException(status_code=401, detail='Invalid email or password')
    now=datetime.utcnow()
    if user.locked_until and user.locked_until>now: raise HTTPException(status_code=423, detail='Account locked for 15 minutes')
    if not verify_password(data.password, user.password_hash):
        user.failed_attempts+=1
        if user.failed_attempts>=5: user.locked_until=now+timedelta(minutes=15)
        db.commit(); raise HTTPException(status_code=401, detail='Invalid email or password')
    user.failed_attempts=0; user.locked_until=None; user.last_login_at=now; db.commit()
    return TokenResponse(access_token=create_access_token(str(user.id)))
