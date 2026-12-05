from fastapi import Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError


class ServiceError(Exception):
    status_code = 400
    headers: dict[str, str] | None = None


class NotFound(ServiceError):
    status_code = 404


class Unauthorized(ServiceError):
    status_code = 401
    headers = {"WWW-Authenticate": "Bearer"}


class Conflict(ServiceError):
    status_code = 409


async def handle_service_error(request: Request, error: ServiceError):
    return JSONResponse(
        status_code=error.status_code, content={"detail": str(error)}, headers=error.headers
    )


async def handle_integrity_error(request: Request, error: IntegrityError):
    # Services check the common cases first. This catches what slips past them,
    # such as a concurrent insert, so the client gets a conflict instead of a 500.
    return JSONResponse(
        status_code=409,
        content={"detail": "The change conflicts with existing data"},
    )
