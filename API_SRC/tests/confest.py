import pytest
from API_SRC.api.auth_api import create_token


@pytest.fixture(scope="session")
def auth_token():
    """
    Get auth token once per test session.
    """
    response = create_token()
    assert response.status_code == 200, "Failed to generate auth token"
    token = response.json().get("token")
    assert token, "Token not found in response"
    return token


@pytest.fixture(scope="session")
def base_url():
    """
    Provide base URL for the API.
    """
    return "https://restful-booker.herokuapp.com"
