"""Auth + RBAC. MVP: JWT with a role claim. Swap for Keycloak/OIDC later."""
from enum import StrEnum

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt

from app.core.config import settings

bearer = HTTPBearer(auto_error=False)


class Role(StrEnum):
    employee = "employee"
    manager = "manager"
    admin = "admin"


def current_user(creds: HTTPAuthorizationCredentials | None = Depends(bearer)) -> dict:
    if settings.app_env == "dev" and creds is None:
        return {"sub": "dev-user", "role": Role.admin, "org": "default"}
    if creds is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED)
    try:
        return jwt.decode(creds.credentials, settings.jwt_secret, algorithms=["HS256"])
    except JWTError as e:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED) from e


def require_role(*roles: Role):
    def checker(user: dict = Depends(current_user)) -> dict:
        if user.get("role") not in roles:
            raise HTTPException(status.HTTP_403_FORBIDDEN)
        return user
    return checker
