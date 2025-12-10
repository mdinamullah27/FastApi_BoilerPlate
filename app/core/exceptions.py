from typing import Any, Dict, Optional
from fastapi import HTTPException, status

class BaseError(Exception):
    def __init__(self, message: str = "", status_code: int = status.HTTP_400_BAD_REQUEST, detail: Any = None):
        self.message = message
        self.status_code = status_code
        self.detail = detail
        super().__init__(message)

class NotFoundError(BaseError):
    def __init__(self, message: str = "Not Found", detail: Any = None):
        super().__init__(message=message, status_code=status.HTTP_404_NOT_FOUND, detail=detail)

class ValidationError(BaseError):
    def __init__(self, message: str = "Validation Error", detail: Any = None):
        super().__init__(message=message, status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=detail)

class AuthenticationError(BaseError):
    def __init__(self, message: str = "Authentication Failed", detail: Any = None):
        super().__init__(message=message, status_code=status.HTTP_401_UNAUTHORIZED, detail=detail)

class PermissionError(BaseError):
    def __init__(self, message: str = "Permission Denied", detail: Any = None):
        super().__init__(message=message, status_code=status.HTTP_403_FORBIDDEN, detail=detail)
