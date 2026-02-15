from tests.conftest import register_user, login_user


def test_admin_create_course(client):
    register_user(client, "Admin", "admin@test.com", "adminpass", "admin")
    login = login_user(client, "admin@test.com", "adminpass")
    token = login.json()["access_token"]

    res = client.post("/courses/", json={
        "title": "Math",
        "code": "MATH101",
        "capacity": 2
    }, headers={"Authorization": f"Bearer {token}"})

    assert res.status_code == 200
    assert res.json()["code"] == "MATH101"


def test_list_courses_public(client):
    res = client.get("/courses/")
    assert res.status_code == 200
    assert isinstance(res.json(), list)
