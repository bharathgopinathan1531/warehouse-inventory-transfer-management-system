def get_admin_token(client):
    client.post(
        "/auth/register",
        json={
            "username": "transferadmin",
            "email": "transferadmin@gmail.com",
            "password": "Test@123",
            "role": "Admin"
        }
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "transferadmin@gmail.com",
            "password": "Test@123"
        }
    )

    return response.json()["access_token"]


def auth_headers(token):
    return {
        "Authorization": f"Bearer {token}"
    }


def create_test_warehouse(
    client,
    token,
    name,
    location
):
    response = client.post(
        "/warehouses",
        json={
            "warehouse_name": name,
            "location": location,
            "manager_name": "Test Manager",
            "is_active": True
        },
        headers=auth_headers(token)
    )

    assert response.status_code == 201
    return response.json()["id"]


def create_test_product(client, token):
    response = client.post(
        "/products",
        json={
            "product_name": "Transfer Test Product",
            "sku": "TRANSFER-PROD-001",
            "stock_quantity": 100,
            "unit_price": 5000
        },
        headers=auth_headers(token)
    )

    assert response.status_code == 201
    return response.json()["id"]


def test_create_transfer(client):
    token = get_admin_token(client)

    source_id = create_test_warehouse(
        client,
        token,
        "Source Warehouse",
        "Chennai"
    )

    destination_id = create_test_warehouse(
        client,
        token,
        "Destination Warehouse",
        "Bangalore"
    )

    product_id = create_test_product(
        client,
        token
    )

    response = client.post(
        "/transfers",
        json={
            "from_warehouse": source_id,
            "to_warehouse": destination_id,
            "product_id": product_id,
            "quantity": 20
        },
        headers=auth_headers(token)
    )

    assert response.status_code == 201

    data = response.json()
    assert data["quantity"] == 20
    assert data["status"] == "Pending"


def test_same_warehouse_validation(client):
    token = get_admin_token(client)

    warehouse_id = create_test_warehouse(
        client,
        token,
        "Same Warehouse Test",
        "Chennai"
    )

    response = client.post(
        "/transfers",
        json={
            "from_warehouse": warehouse_id,
            "to_warehouse": warehouse_id,
            "product_id": 1,
            "quantity": 10
        },
        headers=auth_headers(token)
    )

    assert response.status_code == 400


def test_insufficient_stock(client):
    token = get_admin_token(client)

    source_id = create_test_warehouse(
        client,
        token,
        "Stock Source Warehouse",
        "Chennai"
    )

    destination_id = create_test_warehouse(
        client,
        token,
        "Stock Destination Warehouse",
        "Coimbatore"
    )

    response = client.post(
        "/products",
        json={
            "product_name": "Low Stock Product",
            "sku": "LOW-STOCK-001",
            "stock_quantity": 10,
            "unit_price": 1000
        },
        headers=auth_headers(token)
    )

    assert response.status_code == 201
    product_id = response.json()["id"]

    response = client.post(
        "/transfers",
        json={
            "from_warehouse": source_id,
            "to_warehouse": destination_id,
            "product_id": product_id,
            "quantity": 100
        },
        headers=auth_headers(token)
    )

    assert response.status_code == 400


def test_quantity_must_be_greater_than_zero(client):
    token = get_admin_token(client)

    response = client.post(
        "/transfers",
        json={
            "from_warehouse": 1,
            "to_warehouse": 2,
            "product_id": 1,
            "quantity": 0
        },
        headers=auth_headers(token)
    )

    assert response.status_code == 422