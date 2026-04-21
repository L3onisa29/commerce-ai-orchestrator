from __future__ import annotations

import pytest


@pytest.mark.django_db
def test_health_endpoint(client):
    response = client.get("/api/v1/health/")

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"


@pytest.mark.django_db
def test_product_ingest_endpoint(client):
    response = client.post(
        "/api/v1/workflows/product-ingest/",
        data={
            "source": "merchant-dashboard",
            "raw_payload": {
                "title": "Winter Jacket",
                "sku": "JCK-001",
                "category": "outerwear",
            },
            "trigger": "manual-review",
        },
        content_type="application/json",
    )

    assert response.status_code == 202
    payload = response.json()
    assert payload["status"] == "accepted"
    assert payload["result"]["order_status"] == "catalog_enriched"
