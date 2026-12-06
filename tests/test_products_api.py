def test_public_products_api_returns_json(get_response):
    response = get_response("/api/products")
    assert response.status_code == 200, (
        f"Products API returned HTTP {response.status_code}"
    )
    assert "json" in response.headers.get("Content-Type", "").lower()

    payload = response.json()
    assert isinstance(payload, (list, dict)), (
        "Expected a JSON list or object from the public products API"
    )


def test_public_products_do_not_expose_selected_internal_fields(get_response):
    response = get_response("/api/products")
    assert response.status_code == 200, (
        f"Products API returned HTTP {response.status_code}"
    )

    payload = response.json()
    if isinstance(payload, dict):
        products = payload.get("products", payload.get("data", []))
    else:
        products = payload

    if not isinstance(products, list):
        pytest.skip("API response wrapper is not a recognised product list")

    forbidden_fields = {
        "buyingPrice",
        "vendorDeliveryCost",
        "vendor",
        "maxDiscountAllowed",
    }

    for index, product in enumerate(products):
        if isinstance(product, dict):
            exposed = forbidden_fields.intersection(product.keys())
            assert not exposed, (
                f"Product at index {index} exposes internal fields: "
                f"{sorted(exposed)}"
            )
