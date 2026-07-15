# 🏭 Warehouse Inventory Transfer Management System

A complete backend application built using **FastAPI** for managing warehouses, products, inventory transfers, authentication, authorization, reporting, searching, filtering, and pagination.

The system provides secure RESTful APIs using **JWT Authentication** and **Role-Based Access Control (RBAC)** for Admins and Warehouse Managers.

---

## 📌 Project Overview

The **Warehouse Inventory Transfer Management System** is designed to manage inventory operations across multiple warehouses.

The application allows users to:

- Manage warehouses
- Manage products and stock
- Transfer products between warehouses
- Track transfer status
- Search products by name or SKU
- Filter transfers by status
- View warehouse-wise inventory reports
- Use pagination for large datasets
- Secure APIs using JWT authentication
- Control access based on user roles

---

## 🚀 Features

### 🔐 Authentication & Authorization

- User registration
- User login
- JWT-based authentication
- Secure password hashing
- Role-based access control

### 👥 User Roles

#### Admin

The Admin can:

- Manage all modules
- Manage warehouses
- Manage products
- Manage inventory transfers
- Access reports

#### Warehouse Manager

The Warehouse Manager can:

- Manage products
- Manage inventory transfers
- View permitted inventory information

---

## 🏢 Warehouse Management

Warehouse information includes:

- Warehouse name
- Location
- Manager name
- Active status

### Warehouse APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/warehouses` | Create a warehouse |
| GET | `/warehouses` | Get all warehouses |
| PUT | `/warehouses/{warehouse_id}` | Update a warehouse |
| DELETE | `/warehouses/{warehouse_id}` | Delete a warehouse |

---

## 📦 Product Management

Product information includes:

- Product name
- SKU
- Stock quantity
- Unit price

### Product APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/products` | Create a product |
| GET | `/products` | Get, search, and paginate products |
| PUT | `/products/{product_id}` | Update a product |

### Product Business Rules

- SKU must be unique
- Stock quantity cannot be negative
- Product quantity validation is enforced
- Products can be searched by name or SKU
- Pagination is supported using `page` and `limit`

---

## 🔄 Inventory Transfer Management

Transfer information includes:

- Source warehouse
- Destination warehouse
- Product
- Quantity
- Transfer date
- Transfer status

### Transfer Status

- `Pending`
- `Approved`
- `Completed`
- `Cancelled`

### Transfer APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/transfers` | Create a stock transfer |
| GET | `/transfers` | Get, filter, and paginate transfers |
| GET | `/transfers/{transfer_id}` | Get a specific transfer |
| PUT | `/transfers/{transfer_id}` | Update transfer status |

### Transfer Business Rules

- Transfer quantity must be greater than `0`
- Source and destination warehouses cannot be the same
- Transfer quantity cannot exceed available stock
- Inventory is updated when a transfer is completed
- Cancelled transfers do not affect inventory
- Completed transfers cannot be modified

---

## 📊 Reports & Search

The system supports:

- Warehouse-wise inventory reports
- Product search by product name
- Product search by SKU
- Transfer filtering by status
- Pagination using `page` and `limit`

### Report API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/reports/warehouses/{warehouse_id}/inventory` | View warehouse-wise inventory |

---

## 🛡️ Validation & Security

The application includes:

- Unique SKU validation
- Quantity greater than zero validation
- JWT Authentication
- Password hashing
- Protected API endpoints
- Role-Based Access Control
- Admin access to all modules
- Warehouse Manager access to products and transfers

---

## 🛠️ Technology Stack

- **Python**
- **FastAPI**
- **Pydantic**
- **SQLAlchemy**
- **SQLite**
- **JWT Authentication**
- **Pytest**
- **Uvicorn**
- **Docker**

---

## 📁 Project Structure

```text
warehouse_inventory_transfer/
│
├── app/
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── warehouse.py
│   │   ├── products.py
│   │   ├── transfers.py
│   │   └── reports.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── transfer_service.py
│   │
│   ├── __init__.py
│   ├── auth.py
│   ├── database.py
│   ├── dependencies.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_products.py
│   ├── test_transfers.py
│   └── test_warehouses.py
│
├── .env
├── .gitignore
├── Dockerfile
├── README.md
├── requirements.txt
└── schema.sql
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd warehouse_inventory_transfer
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root directory.

Example:

```env
SECRET_KEY=your_secure_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

> ⚠️ Never upload the `.env` file or real secret keys to GitHub.

---

## ▶️ Run the Application

Start the FastAPI development server:

```bash
uvicorn app.main:app --reload
```

After starting the server, the application will run locally on port `8000`.

### Swagger API Documentation

Open:

```text
http://127.0.0.1:8000/docs
```

---

## 🧪 Testing

The project uses **Pytest** for automated API testing.

Run all tests:

```bash
pytest -v
```

### Test Results

```text
16 passed
```

### Test Coverage

| Test Module | Result |
|---|---|
| Authentication Tests | ✅ 4 Passed |
| Warehouse Tests | ✅ 4 Passed |
| Product Tests | ✅ 4 Passed |
| Transfer Tests | ✅ 4 Passed |
| **Total** | **✅ 16 Passed** |

The test suite validates:

- User registration
- Duplicate user registration
- User login
- Invalid password handling
- Warehouse operations
- Product creation
- Duplicate SKU validation
- Product retrieval
- Product updates
- Transfer creation
- Same source and destination warehouse validation
- Insufficient stock validation
- Transfer status operations
- Quantity validation

---

## 🐳 Docker

### Build the Docker Image

```bash
docker build -t warehouse-inventory-transfer .
```

### Run the Docker Container

```bash
docker run -p 8000:8000 warehouse-inventory-transfer
```

The API will then be available locally on port `8000`.

---

## 📚 API Documentation

FastAPI automatically generates interactive API documentation using Swagger UI.

Start the application:

```bash
uvicorn app.main:app --reload
```

Then open the Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

---

## ✅ Project Status

**Completed**

The project currently includes:

- ✅ FastAPI REST API
- ✅ JWT Authentication
- ✅ Role-Based Authorization
- ✅ Warehouse Management
- ✅ Product Management
- ✅ Inventory Transfer Management
- ✅ Transfer Status Management
- ✅ Warehouse-Wise Inventory Reports
- ✅ Product Search
- ✅ Transfer Filtering
- ✅ Pagination
- ✅ Business Rule Validation
- ✅ Pytest Automated Testing
- ✅ 16 Tests Passing
- ✅ Docker Support
- ✅ Professional Project Structure

---

## 🔮 Future Enhancements

Possible future improvements include:

- PostgreSQL database support
- Alembic database migrations
- Detailed audit logging
- Advanced inventory tracking per warehouse
- CI/CD pipeline using GitHub Actions
- Cloud deployment
- Additional integration tests
- Enhanced API documentation

---

## 👨‍💻 Author

### **Bharath G**

**Backend Developer**

Project developed using:

**Python • FastAPI • SQLAlchemy • Pydantic • JWT • Pytest • Docker**

---

## 📄 License

This project is developed for **educational, learning, and portfolio purposes**.