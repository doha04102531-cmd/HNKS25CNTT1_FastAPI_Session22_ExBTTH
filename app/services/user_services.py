from sqlalchemy.orm import Session
from app.models.user_models import UserModel
from app.schemas.user_schemas import RegisterSchema, LoginSchema
from security import handle_hash_password, verify_password, create_access_token
from fastapi import status
from app.response import CustomeHTTPException
from datetime import datetime


def register_account_service(new_user: RegisterSchema, db: Session):
    user = UserModel(
        full_name=new_user.full_name,
        hash_password=handle_hash_password(new_user.password)
    )
    
    existed_username = db.query(UserModel).filter(UserModel.full_name == user.full_name).first()
    
    if existed_username: 
        raise CustomeHTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            message='Existed',
            detail='Username exitsted'
        )
    
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return user

def login_account_service(infor: LoginSchema, db: Session):
    user = db.query(UserModel).filter(UserModel.full_name == infor.full_name).first()
    
    if not user or not verify_password(infor.password, user.hash_password):
        raise CustomeHTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            message='Incorrect',
            detail='Fullname or password incorrect'
        )
        
    return {
        'access_token': create_access_token({
            'sub': '{user.id}',
            'iat': datetime.now().isoformat(),
            'iat': 30
        }),
        'token_type': 'Bearer'
    }
    