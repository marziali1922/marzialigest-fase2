
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app import models, schemas
from app.deps import role_required

router = APIRouter()

@router.get("/", response_model=list[schemas.IngredientOut])
def list_ingredients(db: Session = Depends(get_db)):
    rows = db.query(models.Ingredient, models.UoM).join(models.UoM, models.UoM.id==models.Ingredient.uom_id).order_by(models.Ingredient.name).all()
    return [{"id":i.id,"name":i.name,"uom_code":u.code,"active":i.active} for i,u in rows]

@router.post("/", response_model=schemas.IngredientOut, dependencies=[Depends(role_required("admin","manager"))])
def create_ingredient(data: schemas.IngredientIn, db: Session = Depends(get_db)):
    uom = db.query(models.UoM).filter_by(code=data.uom_code).first()
    if not uom:
        raise HTTPException(400, "UoM not found")
    ing = models.Ingredient(name=data.name, uom_id=uom.id, active=data.active)
    db.add(ing); db.commit(); db.refresh(ing)
    return {"id":ing.id,"name":ing.name,"uom_code":uom.code,"active":ing.active}
