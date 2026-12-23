def test_register_user(client):

    response = client.post(
        "/auth/register",
        json={
            "name": "Test User",
            "email": "newuser@test.com",
            "password": "Test@123"
        }
    )

    assert response.status_code == 201
    assert response.json()["email"] == "newuser@test.com"
    assert response.json()["role"] == "member"


def test_register_duplicate_email(client):

    payload = {
        "name": "Test User",
        "email": "duplicate@test.com",
        "password": "Test@123"
    }

    client.post("/auth/register", json=payload)

    response = client.post("/auth/register", json=payload)

    assert response.status_code == 409


def test_login_success(client):

    client.post(
        "/auth/register",
        json={
            "name": "Test User",
            "email": "login@test.com",
            "password": "Test@123"
        }
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "login@test.com",
            "password": "Test@123"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_wrong_password(client):

    client.post(
        "/auth/register",
        json={
            "name": "Test User",
            "email": "wrongpass@test.com",
            "password": "Test@123"
        }
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "wrongpass@test.com",
            "password": "WrongPassword"
        }
    )

    assert response.status_code == 401


def test_login_unknown_email(client):

    response = client.post(
        "/auth/login",
        json={
            "email": "unknown@test.com",
            "password": "Test@123"
        }
    )

    assert response.status_code == 401


def test_get_current_user(client, member_headers):

    response = client.get(
        "/auth/me",
        headers=member_headers
    )

    assert response.status_code == 200
    assert response.json()["email"] == "member@test.com"


def test_get_current_user_without_token(client):

    response = client.get("/auth/me")

    assert response.status_code == 401