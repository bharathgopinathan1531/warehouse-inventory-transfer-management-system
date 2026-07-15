def get_admin_token(client):
    client.post(
        "/auth/register",
        json={
            "username": "productadmin",
            "email": "productadmin@gmail.com",
            "password": "Test@123",
            "role": "Admin"
        }
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "productadmin@gmail.com",
            "password": "Test@123"
        }
    )

    return response.json()["access_token"]


def test_create_product(client):
    token = get_admin_token(client)

    response = client.post(
        "/products",
        json={
            "product_name": "Test Laptop",
            "sku": "TEST-LAP-001",
            "stock_quantity": 100,
            "unit_price": 50000
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 201
    assert response.json()["product_name"] == "Test Laptop"
    assert response.json()["sku"] == "TEST-LAP-001"


def test_duplicate_sku(client):
    token = get_admin_token(client)

    product_data = {
        "product_name": "Test Keyboard",
        "sku": "TEST-KEY-001",
        "stock_quantity": 50,
        "unit_price": 1500
    }

    client.post(
        "/products",
        json=product_data,
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    response = client.post(
        "/products",
        json=product_data,
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 400


def test_get_products(client):
    token = get_admin_token(client)

    response = client.get(
        "/products",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200


def test_update_product(client):
    token = get_admin_token(client)

    create_response = client.post(
        "/products",
        json={
            "product_name": "Product To Update",
            "sku": "UPDATE-PROD-001",
            "stock_quantity": 20,
            "unit_price": 1000
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    product_id = create_response.json()["id"]

    response = client.put(
        f"/products/{product_id}",
        json={
            "product_name": "Updated Product",
            "sku": "UPDATE-PROD-001",
            "stock_quantity": 50,
            "unit_price": 2000
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert response.json()["product_name"] == "Updated Product"
    assert response.json()["stock_quantity"] == 50