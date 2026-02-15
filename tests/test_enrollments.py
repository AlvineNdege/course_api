from tests.conftest import login_user


def test_student_enroll_course(client):
    admin_login = login_user(client, "admin@test.com", "adminpass")
    admin_token = admin_login.json()["access_token"]

    course_res = client.post("/courses/", json={
        "title": "Physics",
        "code": "PHY101",
        "capacity": 1
    }, headers={"Authorization": f"Bearer {admin_token}"})

    course_id = course_res.json()["id"]

    student_login = login_user(client, "john@test.com", "password123")
    student_token = student_login.json()["access_token"]

    enroll_res = client.post(f"/enrollments/{course_id}",
        headers={"Authorization": f"Bearer {student_token}"}
    )

    assert enroll_res.status_code == 200
    assert enroll_res.json()["course_id"] == course_id


def test_student_cannot_enroll_twice(client):
    admin_login = login_user(client, "admin@test.com", "adminpass")
    admin_token = admin_login.json()["access_token"]

    course_res = client.post("/courses/", json={
        "title": "Chemistry",
        "code": "CHEM101",
        "capacity": 3
    }, headers={"Authorization": f"Bearer {admin_token}"})

    course_id = course_res.json()["id"]

    student_login = login_user(client, "john@test.com", "password123")
    student_token = student_login.json()["access_token"]

    res1 = client.post(f"/enrollments/{course_id}",
        headers={"Authorization": f"Bearer {student_token}"}
    )
    assert res1.status_code == 200

    res2 = client.post(f"/enrollments/{course_id}",
        headers={"Authorization": f"Bearer {student_token}"}
    )
    assert res2.status_code == 400


def test_course_capacity_enforced(client):
    admin_login = login_user(client, "admin@test.com", "adminpass")
    admin_token = admin_login.json()["access_token"]

    course_res = client.post("/courses/", json={
        "title": "Biology",
        "code": "BIO101",
        "capacity": 1
    }, headers={"Authorization": f"Bearer {admin_token}"})

    course_id = course_res.json()["id"]

    client.post("/auth/register", json={
        "name": "Student2",
        "email": "s2@test.com",
        "password": "password123",
        "role": "student"
    })

    s1_login = login_user(client, "john@test.com", "password123")
    s1_token = s1_login.json()["access_token"]

    s2_login = login_user(client, "s2@test.com", "password123")
    s2_token = s2_login.json()["access_token"]

    res1 = client.post(f"/enrollments/{course_id}",
        headers={"Authorization": f"Bearer {s1_token}"}
    )
    assert res1.status_code == 200

    res2 = client.post(f"/enrollments/{course_id}",
        headers={"Authorization": f"Bearer {s2_token}"}
    )
    assert res2.status_code == 400
