from typing import Annotated
from fastapi import Header, HTTPException, Depends
from sqlmodel import Session, select
from app.db.session import get_session
from app.models.tenant import Tenant


def get_current_tenant(
    x_tenant_key: Annotated[str | None, Header()] = None,
    session: Session = Depends(get_session)
) -> Tenant:
    if not x_tenant_key:
        raise HTTPException(status_code=401, detail="X-Tenant-Key header required")
    
    tenant = session.exec(
        select(Tenant).where(Tenant.api_key == x_tenant_key)
    ).first()
    
    if not tenant:
        raise HTTPException(status_code=401, detail="Invalid tenant key")
    
    if not tenant.is_active:
        raise HTTPException(status_code=401, detail="Tenant is inactive")
    
    return tenant


CurrentTenant = Annotated[Tenant, Depends(get_current_tenant)]
