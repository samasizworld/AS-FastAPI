from src.utils.redis import init_redis
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from src.utils.config import settings

import uvicorn

from src.utils.database import init_db

from src.routers import user_router

# like SIGINT, SIGTERM, etc.
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Perform any startup tasks here
    print("Starting up the application...")
    await init_db()  # Initialize the database connection and create tables if needed
    init_redis()  # Initialize Redis connection
    yield
    # Perform any shutdown tasks here
    print("Shutting down the application...")


app = FastAPI(
    title="Accounting System API",
    description="The Accounting System API description",
    version="1.0.0",
    docs_url="/docs",
    openapi_url="/openapi.json",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization", "ngrok-skip-browser-warning"],
    expose_headers=["Content-Disposition", "Content-Length", "Content-Type"],
    allow_credentials=True,
)

# Register all routers under /api prefix — equivalent to app.setGlobalPrefix('/api')
API_PREFIX = "/api"
app.include_router(user_router.router,        prefix=f"{API_PREFIX}/users",        tags=["Users"])


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=int(settings.APP_PORT),
        reload=True,
    )   