from fastapi import FastAPI
from app.models.user_models import UserModel
from app.routers.user_router import router as user_router
from app.response import handle_exception
from database import Base, engine



app = FastAPI()

handle_exception(app)

Base.metadata.create_all(bind=engine)

app.include_router(user_router)
