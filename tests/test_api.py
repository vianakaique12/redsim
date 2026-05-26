import pytest
from fastapi.testclient import TestClient

from infrastructure.config import get_settings

TEST_TOKEN = "x" * 32


def sample_payload(task_type: str = "recon") -> dict:
    return {
        "type": task_type,
        "payload": {"target": "example.com", "technique": "dns-enum"},
        "created_at": "2026-05-25T14:00:00Z",
    }


@pytest.fixture()
def client(monkeypatch: pytest.MonkeyPatch) -> TestClient:
    monkeypatch.setenv("API_TOKEN", TEST_TOKEN)
    get_settings.cache_clear()

    from main import app

    test_client = TestClient(app)
    yield test_client

    get_settings.cache_clear()


def test_root_ok(client: TestClient) -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["project"] == "RedSim v2"


def test_health_contains_request_id(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert "X-Request-ID" in response.headers


def test_simulate_unauthorized(client: TestClient) -> None:
    response = client.post("/simulate/task", json=sample_payload())

    assert response.status_code == 401


def test_simulate_authorized(client: TestClient) -> None:
    response = client.post(
        "/simulate/task",
        headers={"Authorization": f"Bearer {TEST_TOKEN}"},
        json=sample_payload("recon"),
    )

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "simulated"
    assert body["task_type"] == "recon"
    assert body["technique_id"] == "T1595"
    assert body["technique_name"] == "Active Scanning"
    assert "processed_at" in body


@pytest.mark.parametrize(
    "task_type,expected_id,expected_name",
    [
        ("recon", "T1595", "Active Scanning"),
        ("initial-access-sim", "T1078", "Valid Accounts"),
        ("lateral-movement-sim", "T1021", "Remote Services"),
        ("resource-development", "T1583", "Acquire Infrastructure"),
        ("phishing-sim", "T1566", "Phishing"),
    ],
)
def test_simulate_attack_mapping(
    client: TestClient,
    task_type: str,
    expected_id: str,
    expected_name: str,
) -> None:
    response = client.post(
        "/simulate/task",
        headers={"Authorization": f"Bearer {TEST_TOKEN}"},
        json=sample_payload(task_type),
    )

    assert response.status_code == 200
    body = response.json()
    assert body["technique_id"] == expected_id
    assert body["technique_name"] == expected_name
    assert body["task_type"] == task_type


def test_simulate_unknown_task_type(client: TestClient) -> None:
    response = client.post(
        "/simulate/task",
        headers={"Authorization": f"Bearer {TEST_TOKEN}"},
        json=sample_payload("unknown-type"),
    )

    assert response.status_code == 422


def test_simulate_empty_type_rejected(client: TestClient) -> None:
    response = client.post(
        "/simulate/task",
        headers={"Authorization": f"Bearer {TEST_TOKEN}"},
        json={"type": "", "payload": {}},
    )

    assert response.status_code == 422


def test_simulate_missing_token(client: TestClient) -> None:
    response = client.post(
        "/simulate/task",
        headers={"Authorization": "Bearer wrong_token_that_is_long_enough_here"},
        json=sample_payload(),
    )

    assert response.status_code == 401
