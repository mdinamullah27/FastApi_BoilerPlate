from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.api.v1.routers import api_router
from app.core.config import settings
from app.core.events import create_start_app_handler, create_stop_app_handler
from app.core.exceptions import BaseError
from fastapi.responses import JSONResponse

app = FastAPI(title=settings.PROJECT_NAME)

app.add_event_handler("startup", create_start_app_handler(app))
app.add_event_handler("shutdown", create_stop_app_handler(app))

@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={"message": str(exc.detail)},
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    return JSONResponse(
        status_code=422,
        content={"message": "Validation Error", "details": exc.errors()},
    )

@app.exception_handler(BaseError)
async def base_error_handler(request, exc: BaseError):
    return JSONResponse(
        status_code=exc.status_code,
        content={"message": exc.message, "detail": exc.detail},
    )

@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI Boilerplate"}

app.include_router(api_router, prefix=settings.API_V1_STR)
