from __future__ import annotations

from typing import Any

from fastapi import Depends, HTTPException, Request, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from .security import decode_token
from .store import CrimeSphereStore


bearer_scheme = HTTPBearer(auto_error=False)


def get_store(request: Request) -> CrimeSphereStore:
    if not hasattr(request.app.state, "store"):
        request.app.state.store = CrimeSphereStore()
    return request.app.state.store


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    store: CrimeSphereStore = Depends(get_store),
) -> dict[str, Any]:
    if credentials is None:
        return {
            "email": "investigator@crimesphere.ai",
            "display_name": "Lead Investigator",
            "role": "investigator",
            "auth_mode": "demo",
        }

    try:
        payload = decode_token(credentials.credentials)
    except Exception as exc:  # pragma: no cover - defensive guard for runtime auth failures
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired access token.",
        ) from exc

    email = payload.get("sub")
    role = payload.get("role", "investigator")
    user = store.users.get(email)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found for supplied token.",
        )
    return {
        "email": user["email"],
        "display_name": user["display_name"],
        "role": role,
        "auth_mode": "jwt",
    }


def require_roles(*allowed_roles: str):
    def _dependency(user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
        if allowed_roles and user["role"] not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Role '{user['role']}' cannot access this resource.",
            )
        return user

    return _dependency
