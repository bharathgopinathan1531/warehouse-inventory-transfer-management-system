def get_admin_token(client):
    # Register admin
    client.post(
        "/auth/register",
        json={
            "username": "warehouseadmin",
            "email": "warehouseadmin@gmail.com",
            "password": "Test@123",
            "role": "Admin"
        }
    )

    # Login admin
    response = client.post(
        "/auth/login",
        json={
            "email": "warehouseadmin@gmail.com",
            "password": "Test@123"
        }
    )

    return response.json()["access_token"]


def test_create_warehouse(client):
    token = get_admin_token(client)

    response = client.post(
        "/warehouses",
        json={
            "warehouse_name": "Test Warehouse",
            "location": "Chennai",
            "manager_name": "Test Manager",
            "is_active": True
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 201
    assert response.json()["warehouse_name"] == "Test Warehouse"


def test_get_warehouses(client):
    token = get_admin_token(client)

    response = client.get(
        "/warehouses",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200


def test_update_warehouse(client):
    token = get_admin_token(client)

    create_response = client.post(
        "/warehouses",
        json={
            "warehouse_name": "Warehouse To Update",
            "location": "Chennai",
            "manager_name": "Old Manager",
            "is_active": True
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    warehouse_id = create_response.json()["id"]

    response = client.put(
        f"/warehouses/{warehouse_id}",
        json={
            "warehouse_name": "Updated Warehouse",
            "location": "Coimbatore",
            "manager_name": "New Manager",
            "is_active": True
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert response.json()["warehouse_name"] == "Updated Warehouse"


def test_delete_warehouse(client):
    token = get_admin_token(client)

    create_response = client.post(
        "/warehouses",
        json={
            "warehouse_name": "Warehouse To Delete",
            "location": "Madurai",
            "manager_name": "Delete Manager",
            "is_active": True
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    warehouse_id = create_response.json()["id"]

    response = client.delete(
        f"/warehouses/{warehouse_id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200