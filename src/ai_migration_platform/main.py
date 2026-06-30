from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from starlette.responses import JSONResponse
from time import time
from uuid import uuid4

from ai_migration_platform.api.routes import health, prompts, workflows, reports, metadata
from ai_migration_platform.core.config import get_settings
from ai_migration_platform.core.logging import configure_logging, get_logger
from ai_migration_platform.core.security import ApiKeyMiddleware


def create_app() -> FastAPI:
    settings = get_settings()
    configure_logging(settings.log_level)
    logger = get_logger(__name__)

    app = FastAPI(
        title=settings.name,
        version="1.0.0",
        description="Production-grade platform for AI workflow migration governance.",
        docs_url="/docs" if settings.debug else "/docs",
        redoc_url="/redoc" if settings.debug else None,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.add_middleware(ApiKeyMiddleware)

    @app.middleware("http")
    async def request_context_middleware(request: Request, call_next):
        correlation_id = request.headers.get("X-Correlation-ID", str(uuid4()))
        start = time()

        response = await call_next(request)

        duration_ms = round((time() - start) * 1000, 2)
        response.headers["X-Correlation-ID"] = correlation_id
        logger.info(
            "request_completed",
            extra={
                "method": request.method,
                "path": request.url.path,
                "status_code": response.status_code,
                "duration_ms": duration_ms,
                "correlation_id": correlation_id,
            },
        )
        return response

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(request: Request, exc: Exception):
        logger.exception("unhandled_exception", extra={"path": request.url.path})
        return JSONResponse(status_code=500, content={"detail": "Internal server error"})

    app.include_router(health.router)
    app.include_router(metadata.router, prefix="/v1")
    app.include_router(prompts.router, prefix="/v1")
    app.include_router(workflows.router, prefix="/v1")
    app.include_router(reports.router, prefix="/v1")

    return app
