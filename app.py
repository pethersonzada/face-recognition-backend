import os
import re
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator, ConfigDict
from psycopg_pool import AsyncConnectionPool

PRIVACY_VERSION = "2026-11-v1"


@asynccontextmanager
async def lifespan(app):
    app.state.pool = AsyncConnectionPool(os.environ["DATABASE_URL"], min_size=0, max_size=5, open=False, timeout=10)
    await app.state.pool.open()
    try:
        yield
    finally:
        await app.state.pool.close()


app = FastAPI(title="Face Recognition API", version="0.1.0", lifespan=lifespan, docs_url=None, redoc_url=None, openapi_url=None)
origins = [x.strip() for x in os.getenv("FRONTEND_ORIGINS", "http://localhost:5173").split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_methods=["GET","POST"], allow_headers=["Content-Type"], allow_credentials=False)


class DemoRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=2, max_length=120)
    email: str = Field(min_length=3, max_length=254)
    organization: str = Field(min_length=2, max_length=160)
    message: str = Field(default="", max_length=1000)
    consent: bool
    website: str = Field(default="", max_length=200)

    @field_validator("name", "organization", "email", "message", mode="before")
    @classmethod
    def trim(cls, value):
        return value.strip() if isinstance(value, str) else value

    @field_validator("email")
    @classmethod
    def valid_email(cls, value):
        if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", value):
            raise ValueError("E-mail inválido")
        return value.lower()


@app.get("/health")
async def health(request: Request):
    try:
        async with request.app.state.pool.connection() as conn:
            await conn.execute("SELECT 1")
    except Exception:
        raise HTTPException(503, "Banco indisponível")
    return {"status": "ok"}


@app.post("/v1/demo-requests", status_code=202)
async def submit(data: DemoRequest, request: Request):
    if not data.consent:
        raise HTTPException(422, "Aceite o aviso de privacidade")
    if data.website:
        return {"status": "received"}
    if os.getenv("DEMO_REQUESTS_ENABLED", "false").lower() != "true":
        raise HTTPException(503, "Formulário temporariamente indisponível")
    try:
        async with request.app.state.pool.connection() as conn:
            await conn.execute("SELECT pg_advisory_xact_lock(hashtext(%s))", (data.email,))
            cursor = await conn.execute("SELECT count(*) FROM demo_requests WHERE email=%s AND created_at > now() - interval '1 hour'", (data.email,))
            if (await cursor.fetchone())[0] >= 3:
                raise HTTPException(429, "Limite temporário de solicitações")
            await conn.execute("INSERT INTO demo_requests(name,email,organization,message,privacy_version) VALUES (%s,%s,%s,%s,%s)", (data.name,data.email,data.organization,data.message,PRIVACY_VERSION))
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(503, "Serviço temporariamente indisponível")
    return {"status": "received"}
