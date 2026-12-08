import uuid


def test_create_then_get_account(client):
    created = client.post(
        "/v1/accounts",
        json={"account_holder_name": "Dana Whitfield", "email": "dana@example.com", "loyalty_tier": "GOLD"},
    )
    assert created.status_code == 201
    account_id = created.json()["account_id"]

    fetched = client.get(f"/v1/accounts/{account_id}")
    assert fetched.status_code == 200
    assert fetched.json()["account_holder_name"] == "Dana Whitfield"
    assert fetched.json()["loyalty_tier"] == "GOLD"


def test_create_emits_account_updated(client, publisher):
    created = client.post(
        "/v1/accounts", json={"account_holder_name": "Luis Ortega", "email": "luis@example.com"}
    ).json()

    topic, key, event = publisher.sent[0]
    assert topic == "account.updated"
    assert key == created["account_id"]
    assert event["account_holder_name"] == "Luis Ortega"
    assert event["loyalty_tier"] == "STANDARD"


def test_unknown_account_is_404(client):
    assert client.get(f"/v1/accounts/{uuid.uuid4()}").status_code == 404


def test_partner_linked_account_without_email(client, publisher):
    created = client.post("/v1/accounts", json={"account_holder_name": "Priya Raman"})
    assert created.status_code == 201
    assert created.json()["email"] is None

    _, _, event = publisher.sent[0]
    assert event["schema_version"] == 2
    assert event["email"] is None
    assert event["account_holder_name"] == "Priya Raman"
