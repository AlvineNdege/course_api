from tests.conftest import login_user


def test_get_profile(client):
    login = login_user(client, "john@test.com", "password123")
    token = login.json()["access_token"]

    res = client.get("/users/me", headers={"Authorization": f"Bearer {token}"})
    assert res.status_code == 200
    assert res.json()["email"] == "john@test.com"
