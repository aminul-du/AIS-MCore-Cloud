# Deployment status

**Current state:** Not deployed. This repository contains a development foundation only.

## Local API
From `services/control-plane`: create a Python 3.11+ virtual environment, install `pip install -e ".[dev]"`, then run `uvicorn mcore_api.main:app --host 127.0.0.1 --port 8080`. Check `/health` and `/docs`.

## Production gate
Before network exposure: OIDC/JWT authentication and tenant authorization; security headers; rate limiting; egress controls; secret management; audit persistence; threat-model review; security tests; pinned dependencies/actions; SBOM and image scanning; staging; backup/restore; rollback; monitoring and operational ownership.

No cloud resources are provisioned by this repository.
