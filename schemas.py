from pydantic import BaseModel

class ProductCreate(BaseModel):
    name: str
    category: str
    price: int
    stock: int
    weight: float
    dimensions: str
    rating: float
    verdict: str