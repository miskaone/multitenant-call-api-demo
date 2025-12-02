from uuid import UUID
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select
from app.db.session import get_session
from app.api.deps import CurrentTenant
from app.models.call import Call
from app.models.call_event import CallEvent
from app.schemas.call import CallCreate, CallResponse
from app.schemas.call_event import CallEventCreate, CallEventResponse


router = APIRouter(prefix="/calls", tags=["calls"])


@router.post("", response_model=CallResponse)
def create_call(
    call_in: CallCreate,
    tenant: CurrentTenant,
    session: Session = Depends(get_session)
):
    call = Call(
        tenant_id=tenant.id,
        from_number=call_in.from_number,
        to_number=call_in.to_number
    )
    session.add(call)
    session.commit()
    session.refresh(call)
    return call


@router.get("", response_model=list[CallResponse])
def list_calls(
    tenant: CurrentTenant,
    session: Session = Depends(get_session),
    status: str | None = Query(default=None)
):
    query = select(Call).where(Call.tenant_id == tenant.id)
    if status:
        query = query.where(Call.status == status)
    calls = session.exec(query).all()
    return calls


@router.get("/{call_id}", response_model=CallResponse)
def get_call(
    call_id: UUID,
    tenant: CurrentTenant,
    session: Session = Depends(get_session)
):
    call = session.exec(
        select(Call).where(Call.id == call_id, Call.tenant_id == tenant.id)
    ).first()
    if not call:
        raise HTTPException(status_code=404, detail="Call not found")
    return call


@router.post("/{call_id}/events", response_model=CallEventResponse)
def create_call_event(
    call_id: UUID,
    event_in: CallEventCreate,
    tenant: CurrentTenant,
    session: Session = Depends(get_session)
):
    call = session.exec(
        select(Call).where(Call.id == call_id, Call.tenant_id == tenant.id)
    ).first()
    if not call:
        raise HTTPException(status_code=404, detail="Call not found")
    
    event = CallEvent(
        call_id=call_id,
        tenant_id=tenant.id,
        event_type=event_in.event_type,
        payload=event_in.payload
    )
    session.add(event)
    
    call.updated_at = datetime.utcnow()
    session.add(call)
    
    session.commit()
    session.refresh(event)
    return event
