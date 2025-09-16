from fastapi import APIRouter, Depends, HTTPException, status
from fastapi_jwt_auth import AuthJWT
from app.models.auth import LoginRequest, TokenResponse
from app.services.auth_service import authenticate_user, create_tokens, get_current_user

router = APIRouter(prefix="/auth", tags=["authentication"])

@router.post("/login", response_model=TokenResponse)
def login(request: LoginRequest, Authorize: AuthJWT = Depends()):
    """Login endpoint that returns JWT tokens."""
    try:
        user = authenticate_user(request.username, request.password)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect username or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        return create_tokens(user, Authorize)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post("/refresh", response_model=TokenResponse)
def refresh_token(Authorize: AuthJWT = Depends()):
    """Refresh token endpoint."""
    try:
        Authorize.jwt_refresh_token_required()
        current_user = Authorize.get_jwt_subject()
        
        # Create new access token
        new_access_token = Authorize.create_access_token(subject=current_user)
        return TokenResponse(access_token=new_access_token)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
            headers={"WWW-Authenticate": "Bearer"},
        )

@router.get("/me")
def get_me(Authorize: AuthJWT = Depends()):
    """Get current user information."""
    return get_current_user(Authorize)