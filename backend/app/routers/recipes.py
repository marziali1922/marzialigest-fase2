
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app import models, schemas

router = APIRouter()

@router.get("/", response_model=list[schemas.RecipeOut])
def list_recipes(db: Session = Depends(get_db)):
    rows = db.query(models.Recipe, models.UoM).join(models.UoM, models.UoM.id==models.Recipe.output_uom_id).order_by(models.Recipe.name).all()
    return [{"id":r.id,"name":r.name,"output_qty":float(r.output_qty),"output_uom":u.code} for r,u in rows]
