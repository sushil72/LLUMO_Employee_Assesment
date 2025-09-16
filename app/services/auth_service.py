from fastapi import HTTPException, status
from fastapi_jwt_auth import AuthJWT
from app.models.auth import LoginRequest, TokenResponse
from typing import Optional

# In a real application, you would fetch this from a database
MOCK_USER = {
    "username": "admin",
    "password": "password",  # In real app, this would be hashed
    "roles": ["admin"]
}

class AuthenticationError(HTTPException):
    def __init__(self, detail: str):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=detail,
            headers={"WWW-Authenticate": "Bearer"},
        )

def authenticate_user(username: str, password: str) -> Optional[dict]:
    """Verify username and password."""
    if username == MOCK_USER["username"] and password == MOCK_USER["password"]:
        return MOCK_USER
    return None

def create_tokens(user: dict, Authorize: AuthJWT) -> TokenResponse:
    """Create access and refresh tokens."""
    try:
        # Create access token
        access_token = Authorize.create_access_token(
            subject=user["username"],
            user_claims={"roles": user["roles"]}
        )
        
        # Create refresh token
        refresh_token = Authorize.create_refresh_token(
            subject=user["username"]
        )
        
        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Could not create tokens: {str(e)}"
        )

def get_current_user(Authorize: AuthJWT) -> dict:
    """Get the current authenticated user."""
    try:
        # Verify token and get claims
        Authorize.jwt_required()
        current_user = Authorize.get_jwt_subject()
        claims = Authorize.get_raw_jwt()
        
        return {
            "username": current_user,
            "roles": claims.get("roles", [])
        }
    except Exception as e:
        raise AuthenticationError(detail=str(e))