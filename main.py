from fastapi import FastAPI, Depends
from database.db import Base, engine, get_session
from contextlib import asynccontextmanager
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.middleware.cors import CORSMiddleware
from schemas import Test
from database.models import *


@asynccontextmanager
async def lifespan(app=FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(lifespan=lifespan)

origins = [
    "*",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def healthcheck():
    return {
        "message": "Hello World"
    }


@app.post("/create_item")
async def create_item(item: Test, db: AsyncSession = Depends(get_session)) -> Test:
    return item
