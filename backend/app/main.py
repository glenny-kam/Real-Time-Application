from fastapi import FastAPI
from app.db.database import engine
from app.db.database import Base

import app.models.user
import app.models.order

from app.api.auth import router as auth_router
from app.core.dependencies import get_current_user
from app.models.user import User
from fastapi import Depends
from app.models.restaurant import Restaurant
from app.api.restaurant import router as restaurant_router


app = FastAPI()

Base.metadata.create_all(bind=engine)
app.include_router(restaurant_router)

app.include_router(auth_router)

@app.get("/")
def home():
    return {"message": "Uber Eats backend running 🚀"}

@app.get("/me")
def get_me(
    current_user: User = Depends(get_current_user)
):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "role": current_user.role
    }

