from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.errors import ServiceError, handle_service_error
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

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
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
