
from pydantic import BaseModel, EmailStr
from typing import Optional

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserCreate(BaseModel):
    email: EmailStr
    name: str
    password: str
    role: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    name: str
    role: str

class IngredientIn(BaseModel):
    name: str
    uom_code: str = "g"
    active: bool = True

class IngredientOut(BaseModel):
    id: int
    name: str
    uom_code: str
    active: bool

class MovementIn(BaseModel):
    ingredient_id: int
    movement: str   # purchase | waste_out
    qty: float
    note: Optional[str] = None

class RecipeOut(BaseModel):
    id: int
    name: str
    output_qty: float
    output_uom: str
