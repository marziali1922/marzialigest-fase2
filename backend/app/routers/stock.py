
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app import models, schemas
from app.deps import role_required

router = APIRouter()

@router.post("/movement", dependencies=[Depends(role_required("admin","manager","kitchen"))])
def add_movement(data: schemas.MovementIn, db: Session = Depends(get_db)):
    ing = db.query(models.Ingredient).get(data.ingredient_id)
    if not ing:
        raise HTTPException(404, "Ingredient not found")
    if data.movement not in ["purchase","waste_out"]:
        raise HTTPException(400, "Unsupported movement in demo")
    mov = models.StockMovement(ingredient_id=ing.id, movement=data.movement, qty=data.qty, note=data.note)
    db.add(mov); db.commit()
    return {"status":"ok","id":mov.id}
