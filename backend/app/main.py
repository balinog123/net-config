from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.exc import IntegrityError

from app.core.config import settings
from app.core.errors import ServiceError, handle_integrity_error, handle_service_error
from app.routers import (
    auth,
    credentials,
    deploy,
    devices,
    history,
    projects,
    proxies,
    templates,
    users,
)

app = FastAPI(title="NetConfig Pro API")
app.add_exception_handler(ServiceError, handle_service_error)
app.add_exception_handler(IntegrityError, handle_integrity_error)

if settings.cors_origins:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

app.include_router(auth.router)
app.include_router(devices.router)
app.include_router(credentials.router)
app.include_router(templates.router)
app.include_router(users.router)
app.include_router(history.router)
app.include_router(deploy.router)
app.include_router(projects.router)
app.include_router(proxies.router)
