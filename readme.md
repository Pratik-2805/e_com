# E-Commerce Backend API

A complete RESTful API backend for e-commerce product and cart management built with Django REST Framework.

NOTE : The front is totally made with AI, just to view the content.

## ✨ Features

- ✅ **User Authentication** - JWT-based authentication with token refresh
- ✅ **Product Management** - Full CRUD operations for products
- ✅ **Shopping Cart** - Add, update, remove items with real-time totals
- ✅ **Category Filtering** - Filter products by category
- ✅ **Stock Management** - Automatic stock validation
- ✅ **Responsive Frontend** - Beautiful UI with Tailwind CSS
- ✅ **Admin Panel** - Django admin interface for easy management
- ✅ **RESTful API** - Complete REST API with proper HTTP methods
- ✅ **Pagination** - Paginated product listings
- ✅ **Image Upload** - Product image support

---

## 🛠️ Tech Stack

- **Backend Framework**: Django 4.2
- **API Framework**: Django REST Framework 3.14
- **Authentication**: Simple JWT
- **Database**: SQLite (Development)
- **Frontend**: HTML5, Tailwind CSS, JavaScript
---

## 🚀 Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/ecommerce-backend.git
cd e_com
```

### Step 2: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Database Setup

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser for admin access
python manage.py createsuperuser
```

### Step 5: Run Development Server

```bash
python manage.py runserver
```

### Access Points

- **Frontend**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin
- **API Root**: http://localhost:8000/api/

---

## 📡 API Endpoints

### Base URL
```
http://localhost:8000/api
```

### Quick Reference

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| **Authentication** |
| POST | `/api/auth/register/` | No | Register new user |
| POST | `/api/token/` | No | Login (get JWT tokens) |
| POST | `/api/token/refresh/` | No | Refresh access token |
| **Products** |
| GET | `/api/products/` | No | List all products |
| GET | `/api/products/{id}/` | No | Get product by ID |
| POST | `/api/products/` | Yes | Create new product |
| PUT | `/api/products/{id}/` | Yes | Update product (full) |
| PATCH | `/api/products/{id}/` | Yes | Update product (partial) |
| DELETE | `/api/products/{id}/` | Yes | Delete product |
| GET | `/api/products/by_category/?category=electronics` | No | Filter by category |
| **Cart** |
| GET | `/api/cart/` | Yes | View cart items |
| POST | `/api/cart/` | Yes | Add to cart |
| PUT | `/api/cart/{id}/` | Yes | Update cart item |
| DELETE | `/api/cart/{id}/` | Yes | Remove from cart |
| GET | `/api/cart/summary/` | Yes | Get cart summary |
| DELETE | `/api/cart/clear/` | Yes | Clear entire cart |

---

## 🔐 Authentication

### Register User

**Endpoint:** `POST /api/auth/register/`

**Request:**
```json
{
  "username": "pratik",
  "email": "pratik@gmail.com",
  "password": "1234"
}
```

### Login (Get Token)

**Endpoint:** `POST /api/token/`

**Request:**
```json
{
  "username": "pratik",
  "password": "1234"
}
```

## 📦 Products API

### List All Products

**Endpoint:** `GET /api/products/`

**cURL:**
```bash
curl http://localhost:8000/api/products/
```

### Get Single Product

**Endpoint:** `GET /api/products/1/`

**cURL:**
```bash
curl http://localhost:8000/api/products/1/
```

### Create Product

**Endpoint:** `POST /api/products/`  

**cURL:**
```bash
curl -X POST http://localhost:8000/api/products/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "name": "Gaming Laptop",
    "description": "High-performance gaming laptop",
    "price": 1899.99,
    "stock": 10,
    "category": "electronics"
  }'
```

### Update Product

**Endpoint:** `PUT /api/products/1/`  

**cURL:**
```bash
curl -X PUT http://localhost:8000/api/products/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "name": "Updated Laptop",
    "description": "Updated description",
    "price": 1199.99,
    "stock": 20,
    "category": "electronics"
  }'
```

### Delete Product

**Endpoint:** `DELETE /api/products/1/`  

**cURL:**
```bash
curl -X DELETE http://localhost:8000/api/products/1/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## 🛒 Cart API

**Note:** All cart endpoints require authentication.

### View Cart

**Endpoint:** `GET /api/cart/`

**cURL:**
```bash
curl http://localhost:8000/api/cart/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Add to Cart

**Endpoint:** `POST /api/cart/`

**cURL:**
```bash
curl -X POST http://localhost:8000/api/cart/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "product": 1,
    "quantity": 2
  }'
```

### Update Cart Item

**Endpoint:** `PUT /api/cart/1/`

**cURL:**
```bash
curl -X PUT http://localhost:8000/api/cart/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "product": 1,
    "quantity": 5
  }'
```

### Remove from Cart

**Endpoint:** `DELETE /api/cart/1/`

**cURL:**
```bash
curl -X DELETE http://localhost:8000/api/cart/1/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```
