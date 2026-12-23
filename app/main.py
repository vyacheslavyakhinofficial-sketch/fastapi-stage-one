from contextlib import asynccontextmanager
import logging
from time import perf_counter
from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from app.database.session import engine
from app.models.base import Base
from app.api.tasks import task_router
from app.api.categories import category_router
from app.core.config import CORS_ORIGINS
from app.core.logging import configure_logging

configure_logging()

@asynccontextmanager
async def lifespan(app: FastAPI):
    with engine.connect() as conn:
        Base.metadata.create_all(bind=engine)
    yield
    engine.dispose()


app = FastAPI(lifespan=lifespan)
logger = logging.getLogger("app.middleware")

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

# ДОБАВЛЕНИЕ ЛОГОВ
@app.middleware("http")
async def log_requests(request: Request, call_next) -> Response:
    started_at = perf_counter()
    try:
        response: Response = await call_next(request)
    except Exception:
        duration_ms = (perf_counter() - started_at) * 1000
        logger.exception(
            "Request failed: %s %s completed_in=%.2fms",
            request.method,
            request.url.path,
            duration_ms,
        )
        raise

    duration_ms = (perf_counter() - started_at) * 1000
    logger.info(
        "%s %s -> %s (%.2f ms)",
        request.method,
        request.url.path,
        response.status_code,
        duration_ms,
    )
    return response


request_counter = 0


@app.middleware("http")
async def count_requests(request: Request, call_next) -> Response:
    global request_counter
    request_counter += 1

    response: Response = await call_next(request)

    response.headers["X-Request-Number"] = str(request_counter)
    return response

# ДОБАВЛЕНИЕ РОУТОВ
app.include_router(task_router)
app.include_router(category_router)