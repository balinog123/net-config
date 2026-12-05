from fastapi import Request
from fastapi.responses import JSONResponse


class ServiceError(Exception):
    status_code = 400


class NotFound(ServiceError):
    status_code = 404


class Unauthorized(ServiceError):
    status_code = 401


async def handle_service_error(request: Request, error: ServiceError):
    return JSONResponse(status_code=error.status_code, content={"detail": str(error)})
