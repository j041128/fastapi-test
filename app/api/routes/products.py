from fastapi import APIRouter
from sqlmodel import col, func, select

from app.api.deps import SessionDep
from app.models.product import (
    Product,
    ProductPublic,
    ProductsPublic,
)

router = APIRouter(prefix="/products", tags=["products"])

@router.get("/", response_model=ProductsPublic)
def read_products(
    session: SessionDep, skip: int = 0, limit: int = 100
) -> Any:
    count_statement = (
        select(func.count())
        .select_from(Product)
    )
    count = session.exec(count_statement).one()
    statetemnt = (
        select(Product)
        .order_by(col(Product.created_at).desc())
        .offset(skip)
        .limit(limit)
    )
    products = session.exec(statetemnt).all()

    return ProductsPublic(data=products, count=count)