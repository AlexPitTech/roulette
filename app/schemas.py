from pydantic import BaseModel


class ItemResponse(BaseModel):
    id: int
    name: str
    img: str

    class Config:
        from_attributes = True


class CategoryResponse(BaseModel):
    name: str
    items: list[ItemResponse]

    class Config:
        from_attributes = True