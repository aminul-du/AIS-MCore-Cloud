from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="AIS-MCore-Cloud Control Plane",
    version="0.1.0",
    description="Local-only modular control-plane foundation. Provider writes are not implemented.",
)


class ProviderDescriptor(BaseModel):
    provider_id: str
    display_name: str
    integration_status: str
    access_mode: str


@app.get("/health", tags=["system"])
def health() -> dict[str, str | bool]:
    """Liveness only; does not imply provider connectivity or production readiness."""
    return {"status": "ok", "writes_enabled": False, "production_ready": False}


@app.get("/api/v1/providers", response_model=list[ProviderDescriptor], tags=["providers"])
def list_providers() -> list[ProviderDescriptor]:
    """Return planned integrations without contacting providers."""
    entries = [
        ("ganeti", "Ganeti"),
        ("proxmox", "Proxmox VE"),
        ("openstack", "OpenStack"),
        ("kubernetes", "Kubernetes"),
        ("aws", "AWS"),
        ("oci", "Oracle Cloud Infrastructure"),
        ("gcp", "Google Cloud"),
        ("azure", "Microsoft Azure"),
    ]
    return [
        ProviderDescriptor(
            provider_id=provider_id,
            display_name=display_name,
            integration_status="planned",
            access_mode="read-only",
        )
        for provider_id, display_name in entries
    ]
