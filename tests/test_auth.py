def test_register_user(client):
    response = client.post(
        "/auth/register",
        json={
            "username": "testadmin",
            "email": "testadmin@gmail.com",
            "password": "Test@123",
            "role": "Admin"
        }
    )

    assert response.status_code == 201


def test_duplicate_registration(client):
    response = client.post(
        "/auth/register",
        json={
            "username": "testadmin",
            "email": "testadmin@gmail.com",
            "password": "Test@123",
            "role": "Admin"
        }
    )

    assert response.status_code in [400, 409]


def test_login_user(client):
    response = client.post(
        "/auth/login",
        json={
            "email": "testadmin@gmail.com",
            "password": "Test@123"
        }
    )

    assert response.status_code == 200

    data = response.json()
    assert "access_token" in data
    assert data["token_type"].lower() == "bearer"


def test_login_with_wrong_password(client):
    response = client.post(
        "/auth/login",
        json={
            "email": "testadmin@gmail.com",
            "password": "WrongPassword123"
        }
    )

    assert response.status_code == 401