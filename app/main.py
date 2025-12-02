from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlmodel import Session, select
from app.db.base import create_all_tables
from app.db.session import engine
from app.models.tenant import Tenant
from app.models.call import Call
from app.models.call_event import CallEvent
from app.api.routes.calls import router as calls_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_all_tables()
    seed_demo_tenant()
    yield


def seed_demo_tenant():
    with Session(engine) as session:
        existing = session.exec(
            select(Tenant).where(Tenant.api_key == "demo-tenant-key")
        ).first()
        if not existing:
            tenant = Tenant(
                name="Demo Tenant",
                api_key="demo-tenant-key",
                is_active=True
            )
            session.add(tenant)
            session.commit()


app = FastAPI(
    title="multitenant_call_api_demo - Multi-tenant Call API Demo",
    description="A minimal FastAPI service demonstrating tenant-scoped call management",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
def health():
    return {"status": "ok", "service": "multi-tenant-call-api"}


app.include_router(calls_router)
