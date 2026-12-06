def test_homepage_is_available(get_response):
    response = get_response("/")
    assert response.status_code == 200, (
        f"Homepage returned HTTP {response.status_code}"
    )
    assert "text/html" in response.headers.get("Content-Type", "").lower()


def test_catalog_page_is_available(get_response):
    response = get_response("/catalog")
    assert response.status_code == 200, (
        f"Catalog returned HTTP {response.status_code}"
    )
    assert "text/html" in response.headers.get("Content-Type", "").lower()
