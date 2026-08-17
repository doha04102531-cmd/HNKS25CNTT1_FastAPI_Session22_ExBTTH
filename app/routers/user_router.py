from fastapi import Depends, status, APIRouter, Request
from app.services.user_services import register_account_service, login_account_service
from app.schemas.user_schemas import RegisterSchema, UserResponse, LoginSchema
from app.response import CustomeHTTPException, create_response, BaseResponse
from database import get_db
from sqlalchemy.orm import Session
from user_middleware import get_current_profile_user
from app.models.user_models import UserModel


router = APIRouter(prefix='/api', tags=['Users'])

@router.post('/register', response_model=BaseResponse[UserResponse], status_code=status.HTTP_201_CREATED)
def register_account(request: Request, new_user: RegisterSchema, db: Session = Depends(get_db)):
    user = register_account_service(new_user, db)
    
    if user == 'Username existed':
        raise CustomeHTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            message='Existed',
            detail='Username exitsted'
        )
        
    return create_response(
        request,
        status.HTTP_201_CREATED,
        'Success',
        user
    )
    
@router.post('/login')
def login_account(info: LoginSchema, db: Session =Depends(get_db)):
    user = login_account_service(info, db)
    
    return user

@router.get('/profile')
def get_profile(request: Request, user: UserModel = Depends(get_current_profile_user)):
    return create_response(
        request,
        status.HTTP_200_OK,
        'Success',
        user
    )