from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.routes.employee import router as employee_router
from app.routes.auth import router as auth_router
from fastapi_jwt_auth import AuthJWT
from fastapi_jwt_auth.exceptions import AuthJWTException
from fastapi.middleware.cors import CORSMiddleware
from app.config import Settings

app = FastAPI(title="Employee Assessment API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# JWT configuration
@AuthJWT.load_config
def get_config():
    return Settings()

# Exception handler for JWT auth
@app.exception_handler(AuthJWTException)
async def authjwt_exception_handler(request: Request, exc: AuthJWTException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": str(exc)}
    )

# Include routers
app.include_router(auth_router)    # Add auth router first
app.include_router(employee_router)  # Add employee router second