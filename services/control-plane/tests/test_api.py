from fastapi.testclient import TestClient

from mcore_api.main import app

client = TestClient(app)


def test_health_is_explicitly_non_production() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "writes_enabled": False,
        "production_ready": False,
    }


def test_provider_catalog_is_read_only_and_planned() -> None:
    response = client.get("/api/v1/providers")
    assert response.status_code == 200
    providers = response.json()
    assert {item["provider_id"] for item in providers} == {
        "ganeti", "proxmox", "openstack", "kubernetes", "aws", "oci", "gcp", "azure"
    }
    assert all(item["access_mode"] == "read-only" for item in providers)
    assert all(item["integration_status"] == "planned" for item in providers)
