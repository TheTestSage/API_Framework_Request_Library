from API_SRC.api.auth_api import create_token


def test_create_token():
    response = create_token()

    print("\n========== DEBUG START ==========")
    print(f"[DEBUG] Status code    : {response.status_code}")
    print(f"[DEBUG] JSON response  : {response.json()}")
    print("========== DEBUG END ==========\n")

    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    token = response.json().get("token")
    assert token is not None, "Token was not found in the response."


