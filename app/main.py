import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.routes import router
from app.config import settings

logging.basicConfig(
    level=logging.INFO if settings.environment == "production" else logging.DEBUG,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


def create_app() -> FastAPI:
    app = FastAPI(title=settings.app_name)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(router)

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(request, exc):
        # Never leak internal details (stack traces, config, keys) to the client.
        logger.exception("Unhandled error while processing request")
        return JSONResponse(status_code=500, content={"error": "Internal server error."})

    return app


app = create_app()


def run_app():
    print(f"Starting {settings.app_name}")
    print(f"Environment: {settings.environment}")
    print("Foundation is working.")
