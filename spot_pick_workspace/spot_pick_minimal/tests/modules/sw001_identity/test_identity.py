import pytest
from httpx import AsyncClient, ASGITransport
from spot_pick_minimal.app.main import app

@pytest.mark.sw001
@pytest.mark.asyncio
async def test_signin_success_with_primary_location_clearance():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        res = await ac.post("/api/v1/auth/login", json={
            "username": "tc_operator_village_1",
            "password_plain": "mock_hash_op1",
            "target_trade_center_id": "10000000-0000-0000-0000-000000000001"
        })
    assert res.status_code == 200
    assert "access_token" in res.json()

@pytest.mark.sw001
@pytest.mark.asyncio
async def test_signin_failure_on_invalid_credential_mismatch():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        res = await ac.post("/api/v1/auth/login", json={
            "username": "tc_operator_village_1",
            "password_plain": "wrong",
            "target_trade_center_id": "10000000-0000-0000-0000-000000000001"
        })
    assert res.status_code == 401

@pytest.mark.sw001
@pytest.mark.asyncio
async def test_signin_rejects_unmapped_location_targets():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        res = await ac.post("/api/v1/auth/login", json={
            "username": "tc_operator_village_2",
            "password_plain": "mock_hash_op2",
            "target_trade_center_id": "10000000-0000-0000-0000-000000000001"
        })
    assert res.status_code == 403
