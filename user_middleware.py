from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import HTTPException, status, Depends
from sqlalchemy.orm import Session
from app.models.user_models import UserModel
from database import get_db
from security import decode_access_token
from app.response import CustomeHTTPException


security = HTTPBearer()

def get_current_profile_user(
    cred: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = cred.credentials
    payload = decode_access_token(token)
    
    if payload == 'Token exp':
        raise CustomeHTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            message='Failed',
            detail='The token has expired.'
        )
    elif payload == 'Token invalid':
        raise CustomeHTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            message='Failed',
            detail='The token incorrect.'
        )
    user = db.query(UserModel).filter(UserModel.id == payload.get('sub')).first()
    
    if not user: 
        raise CustomeHTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            message='Failed',
            detail='Not found user'
        )
    
    return {
        'message': f"Welcome, <{user.full_name}>!"
    }