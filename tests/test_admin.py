from tests.conftest import login_user


def test_admin_view_all_enrollments(client):
    login = login_user(client, "admin@test.com", "adminpass")
    token = login.json()["access_token"]

    res = client.get("/admin/enrollments", headers={"Authorization": f"Bearer {token}"})
    assert res.status_code == 200
    assert isinstance(res.json(), list)
