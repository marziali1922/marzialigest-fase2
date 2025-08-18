
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth, ingredients, recipes, stock

app = FastAPI(title="MarzialiGest API", version="0.2")

origins = os.getenv("CORS_ORIGINS", "*").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(ingredients.router, prefix="/ingredients", tags=["ingredients"])
app.include_router(recipes.router, prefix="/recipes", tags=["recipes"])
app.include_router(stock.router, prefix="/stock", tags=["stock"])

@app.get("/health")
def health():
    return {"status": "ok"}
