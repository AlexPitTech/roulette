from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api import router as api
from app.container import Base, engine

app = FastAPI(title="Categories API")

app.add_middleware(
    CORSMiddleware,
    allow_origins= ["*"],   # or ["*"] for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.mount("/img", StaticFiles(directory="storage/img"), name="img")
app.mount("/index", StaticFiles(directory="web", html=True), name="spa")

app.include_router(
    api,
    prefix="/api/v1",
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup
    Base.metadata.create_all(bind=engine)
    yield