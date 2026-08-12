# FastAPI E-Commerce Backend

A REST API for an e-commerce store built with **FastAPI** and **PostgreSQL**. It includes JWT auth with role-based access, product management, a shopping cart, checkout, and order history.

**Repo:** [abhishekdk62/fast-api-ecomerce-backend](https://github.com/abhishekdk62/fast-api-ecomerce-backend)

---

## Features

### Authentication
- Signup and signin with JWT
- Roles: `admin` and `user`
- Profile endpoint
- Password hashing with bcrypt
- Forgot / reset password via Gmail SMTP

### Products
- Admin-only create, update, and delete
- Public listing with pagination, filters, and search
- Product detail view

### Cart (users)
- Add, update, and remove cart items
- View cart with nested product details

### Checkout and orders (users)
- Checkout from cart (dummy payment)
- Create an order with totals and line items
- View order history and order details

### Security
- JWT-protected routes
- Role checks for admin vs user
- Pydantic validators for email, password, and product data
- SQLAlchemy models with Alembic migrations

---

## Tech stack

- Python 3.11
- FastAPI
- PostgreSQL
- SQLAlchemy ORM
- Alembic
- Pydantic
- Gmail SMTP (password reset)

---

## Project structure

```
app/
├── auth/               # Signup, signin, JWT, password reset
│   ├── models.py
│   ├── schemas.py
│   ├── routes.py
│   └── utils.py
├── products/           # Product CRUD and listing
│   ├── models.py
│   ├── schemas.py
│   ├── routes.py
│   └── public_routes.py
├── cart/               # Cart management
│   ├── models.py
│   ├── schemas.py
│   └── routes.py
├── orders/             # Checkout and order history
│   ├── models.py
│   ├── schemas.py
│   ├── checkout_routes.py
│   └── order_routes.py
├── core/               # Config, database, logging
│   ├── config.py
│   ├── database.py
│   └── logger.py
├── seed/
│   └── seed_product.py
├── postman/
│   └── E_Commerce.postman_collection.json
└── main.py
```

---

## Setup

### 1. Clone and install

```bash
git clone https://github.com/abhishekdk62/fast-api-ecomerce-backend.git
cd fast-api-ecomerce-backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql://postgres:yourpass@localhost:5432/ecommerce_db
SECRET_KEY=your_jwt_secret
ALGORITHM=HS256

EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USER=yourgmail@gmail.com
EMAIL_PASSWORD=your_app_password
```

### 3. Run migrations

```bash
alembic upgrade head
```

### 4. Start the server

```bash
uvicorn app.main:app --reload
```

API docs: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## Password reset

1. `POST /auth/forgot-password` with email — sends a reset token
2. `POST /auth/reset-password` with token and new password

---

## Postman

Import `app/postman/E_Commerce.postman_collection.json` to try:

- Signup / login
- Cart
- Checkout and orders
- Password reset

---

## Permissions

| Action               | User | Admin |
| -------------------- | ---- | ----- |
| Sign up / login      | Yes  | Yes   |
| JWT-protected routes | Yes  | Yes   |
| View products        | Yes  | Yes   |
| Create / edit products | No | Yes   |
| Use cart             | Yes  | No    |
| Checkout and orders  | Yes  | No    |

---

## Seed products

```bash
python -m app.seed.seed_product
```

This inserts sample products for local testing.

---

## Notes

- Use a Gmail App Password for SMTP in development
- Email is sent with `smtplib`
- OpenAPI docs are available at `/docs`

---

## Author

Abhishek — [abhishekdk62](https://github.com/abhishekdk62)
