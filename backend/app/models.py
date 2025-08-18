
from sqlalchemy.orm import declarative_base, Mapped, mapped_column
from sqlalchemy import Integer, String, Numeric, ForeignKey, Boolean, DateTime, Text
from sqlalchemy.sql import func

Base = declarative_base()

class UoM(Base):
    __tablename__ = "uom"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    code: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String, nullable=False)

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String, nullable=False)
    role: Mapped[str] = mapped_column(String, nullable=False, default="viewer")
    password_hash: Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped = mapped_column(DateTime(timezone=True), server_default=func.now())

class Ingredient(Base):
    __tablename__ = "ingredients"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    uom_id: Mapped[int] = mapped_column(Integer, ForeignKey("uom.id"), nullable=False)
    active: Mapped[bool] = mapped_column(Boolean, default=True)

class Recipe(Base):
    __tablename__ = "recipes"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    output_qty: Mapped[float] = mapped_column(Numeric(12,3), nullable=False)
    output_uom_id: Mapped[int] = mapped_column(Integer, ForeignKey("uom.id"), nullable=False)

class StockMovement(Base):
    __tablename__ = "stock_movements"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    ingredient_id: Mapped[int] = mapped_column(Integer, ForeignKey("ingredients.id"), nullable=False)
    movement: Mapped[str] = mapped_column(String, nullable=False)  # purchase | waste_out
    qty: Mapped[float] = mapped_column(Numeric(14,3), nullable=False)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped = mapped_column(DateTime(timezone=True), server_default=func.now())
