from fastapi import Query  # Import Query for query parameter validation
from pydantic import BaseModel  # Import BaseModel for data validation

class PaginationParams(BaseModel):  # Define a model for pagination parameters
    page: int = 1  # Default page number is 1
    size: int = 10  # Default page size is 10
    skip: int = 0  # Default skip value is 0

def get_pagination_params(  # Dependency function to get pagination parameters
    page: int = Query(1, ge=1, description="Page number"),  # Page query param, min 1
    size: int = Query(10, ge=1, le=100, description="Page size"),  # Size query param, min 1, max 100
) -> PaginationParams:  # Returns a PaginationParams object
    skip = (page - 1) * size  # Calculate the number of items to skip
    return PaginationParams(page=page, size=size, skip=skip)  # Return the pagination parameters object

