from fastapi.testclient import TestClient
from sqlmodel import Session
from app.models.tenant import Tenant


def test_create_call(client: TestClient, test_tenant: Tenant):
    response = client.post(
        "/calls",
        headers={"X-Tenant-Key": test_tenant.api_key},
        json={"from_number": "+1234567890", "to_number": "+0987654321"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["from_number"] == "+1234567890"
    assert data["to_number"] == "+0987654321"
    assert data["status"] == "pending"
    assert data["tenant_id"] == str(test_tenant.id)


def test_get_call(client: TestClient, test_tenant: Tenant):
    create_response = client.post(
        "/calls",
        headers={"X-Tenant-Key": test_tenant.api_key},
        json={"from_number": "+1111111111", "to_number": "+2222222222"}
    )
    call_id = create_response.json()["id"]
    
    response = client.get(
        f"/calls/{call_id}",
        headers={"X-Tenant-Key": test_tenant.api_key}
    )
    assert response.status_code == 200
    assert response.json()["id"] == call_id


def test_list_calls_with_status_filter(client: TestClient, test_tenant: Tenant):
    client.post(
        "/calls",
        headers={"X-Tenant-Key": test_tenant.api_key},
        json={"from_number": "+1111111111", "to_number": "+2222222222"}
    )
    
    response = client.get(
        "/calls?status=pending",
        headers={"X-Tenant-Key": test_tenant.api_key}
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert all(c["status"] == "pending" for c in data)


def test_missing_tenant_key(client: TestClient):
    response = client.get("/calls")
    assert response.status_code == 401
    assert response.json()["detail"] == "X-Tenant-Key header required"


def test_invalid_tenant_key(client: TestClient):
    response = client.get(
        "/calls",
        headers={"X-Tenant-Key": "invalid-key"}
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid tenant key"


def test_create_call_event(client: TestClient, test_tenant: Tenant):
    create_response = client.post(
        "/calls",
        headers={"X-Tenant-Key": test_tenant.api_key},
        json={"from_number": "+1111111111", "to_number": "+2222222222"}
    )
    call_id = create_response.json()["id"]
    
    event_response = client.post(
        f"/calls/{call_id}/events",
        headers={"X-Tenant-Key": test_tenant.api_key},
        json={"event_type": "ringing", "payload": {"ring_count": 1}}
    )
    assert event_response.status_code == 200
    event_data = event_response.json()
    assert event_data["event_type"] == "ringing"
    assert event_data["payload"]["ring_count"] == 1
    assert event_data["call_id"] == call_id
