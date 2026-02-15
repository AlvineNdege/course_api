def test_register_student(client):
    res = client.post("/auth/register", json={
        "name": "John",
        "email": "john@test.com",
        "password": "password123",
        "role": "student"
    })
    assert res.status_code == 200


def test_login_student(client):
    res = client.post("/auth/login", json={
        "email": "john@test.com",
        "password": "password123"
    })
    assert res.status_code == 200
    assert "access_token" in res.json()
