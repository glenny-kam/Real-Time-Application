from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException
from app.core.security import verify_access_token
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError

from app.db.database import SessionLocal
from app.models.restaurant import Restaurant
from app.schemas.restaurant import RestaurantCreate, RestaurantResponse

router = APIRouter(prefix="/restaurants", tags=["Restaurants"])

# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create Restaurant
@router.post("/", response_model=RestaurantResponse)
def create_restaurant(
    restaurant: RestaurantCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(get_current_user)
):
    if user.get("role") != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only admins can create restaurants"
        )

    new_restaurant = Restaurant(
        name=restaurant.name,
        description=restaurant.description,
        location=restaurant.location,
        image_url=restaurant.image_url
    )

    db.add(new_restaurant)
    db.commit()
    db.refresh(new_restaurant)

    return new_restaurant

# Get All Restaurants
@router.get("/", response_model=list[RestaurantResponse])
def get_restaurants(db: Session = Depends(get_db)):
    return db.query(Restaurant).all()

# getting single restaurant
@router.get("/{restaurant_id}", response_model=RestaurantResponse)
def get_restaurant(restaurant_id: int, db: Session = Depends(get_db)):

    restaurant = db.query(Restaurant).filter(Restaurant.id == restaurant_id).first()

    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")

    return restaurant

# updating restaurant
@router.put("/{restaurant_id}", response_model=RestaurantResponse)
def update_restaurant(
    restaurant_id: int,
    updated_data: RestaurantCreate,
    db: Session = Depends(get_db)
):

    restaurant = db.query(Restaurant).filter(Restaurant.id == restaurant_id).first()

    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")

    for key, value in updated_data.dict().items():
        setattr(restaurant, key, value)

    db.commit()
    db.refresh(restaurant)

    return restaurant

# deleting restaurant
@router.delete("/{restaurant_id}")
def delete_restaurant(restaurant_id: int, db: Session = Depends(get_db)):

    restaurant = db.query(Restaurant).filter(Restaurant.id == restaurant_id).first()

    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")

    db.delete(restaurant)
    db.commit()

    return {"message": "Restaurant deleted successfully"}

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = verify_access_token(token)

        if payload is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid or expired token"
            )

        return payload

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Could not validate token"
        )
    
@router.post("/", response_model=RestaurantResponse)
def create_restaurant(
    restaurant: RestaurantCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(get_current_user)
):
    if user.get("role") != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only admins can create restaurants"
        )

    new_restaurant = Restaurant(
        name=restaurant.name,
        description=restaurant.description,
        location=restaurant.location,
        image_url=restaurant.image_url
    )

    db.add(new_restaurant)
    db.commit()
    db.refresh(new_restaurant)

    return new_restaurant