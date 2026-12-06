import os

import pytest
import requests


@pytest.fixture(scope="session")
def base_url():
    return os.getenv("BASE_URL", "https://www.nafasat.co").rstrip("/")


@pytest.fixture(scope="session")
def http():
    session = requests.Session()
    session.headers.update({
        "User-Agent": "Nafasat-QA-Academic-Testing/1.0",
        "Accept": "text/html,application/json,*/*",
    })
    yield session
    session.close()


@pytest.fixture
def get_response(http, base_url):
    def _get(path):
        try:
            return http.get(
                f"{base_url}{path}",
                timeout=(5, 15),
                allow_redirects=True,
            )
        except requests.RequestException as exc:
            pytest.fail(f"GET {path} could not be completed: {exc}")
    return _get
