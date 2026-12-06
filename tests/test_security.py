def test_x_content_type_options_header_is_present(get_response):
    response = get_response("/")
    assert response.status_code == 200, (
        f"Could not inspect headers; homepage returned HTTP {response.status_code}"
    )

    headers = {key.lower(): value for key, value in response.headers.items()}
    assert "x-content-type-options" in headers, (
        "Missing X-Content-Type-Options. "
        f"Observed response headers: {sorted(headers.keys())}"
    )


def test_homepage_response_time_is_within_project_threshold(get_response):
    """A single-request observation, not a benchmark or load test."""
    response = get_response("/")
    elapsed = response.elapsed.total_seconds()

    assert response.status_code == 200
    assert elapsed < 15, (
        f"Homepage took {elapsed:.2f}s; project threshold is 15s"
    )
