from typing import Any, Dict, List, TypeVar, Generic
from pydantic import BaseModel

T = TypeVar("T")

class Page(BaseModel, Generic[T]):
    items: List[T]
    total: int
    page: int
    size: int
    pages: int

def paginate(items: List[Any], page: int, size: int, total: int) -> Page[Any]:
    pages = (total + size - 1) // size
    return Page(
        items=items,
        total=total,
        page=page,
        size=size,
        pages=pages
    )
