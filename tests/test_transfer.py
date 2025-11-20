from decimal import Decimal

from fastapi.testclient import TestClient

from cmd.api_server.main import app


client = TestClient(app)


def test_transfer_demo_to_demo2():
    # Önce demo-1 ve demo-2 bakiyelerini al
    client.post(
        "/transactions/transfer",
        json={
            "from_account_id": "demo-1",
            "to_account_id": "demo-2",
            "amount": "10.00",
            "currency": "TRY",
        },
    )
    resp_from = client.get("/accounts/demo-1/balance")
    resp_to = client.get("/accounts/demo-2/balance")

    assert resp_from.status_code == 200
    assert resp_to.status_code == 200
