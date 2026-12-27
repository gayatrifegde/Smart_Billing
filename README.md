# ⚡ Smart Billing

A full-stack Point of Sale (POS) and billing web application built to simplify product management, customer management, inventory tracking, and billing operations.

## 🚀 Project Overview

Smart Billing is a web-based billing application developed using React.js and Django REST Framework. It provides a POS interface where users can manage products, add items to the cart, calculate bills, and handle customer and inventory data through REST APIs.

## ✨ Features

- **User Authentication:** Secure login using JWT authentication.
- **POS Terminal:** Interactive billing interface with product search and cart management.
- **Product Management:** Manage product details, pricing, and available stock.
- **Inventory Management:** Add stock and reduce stock through dedicated API endpoints.
- **Customer Management:** Create, view, update, and search customer records.
- **Billing Calculations:** Calculate subtotal, discount, tax, and grand total.
- **Payment Options:** Cash, Card, and UPI payment selections in the POS interface.
- **Invoice Management:** Backend API for invoice operations.
- **Analytics Dashboard:** Sales and payment-method charts using Recharts.
- **Print Support:** Print the billing interface.

## 🛠️ Tech Stack

### Frontend
- React.js
- JavaScript (ES6+)
- HTML5
- CSS3
- Tailwind CSS
- Vite
- Axios
- Recharts

### Backend
- Python
- Django
- Django REST Framework
- Django REST Framework Simple JWT
- REST API

### Database
- SQLite

### Tools
- Visual Studio Code
- Postman
- Git
- GitHub

## 📂 Project Structure

```text
Smart_Billing/
│
├── backend/
│   ├── config/
│   ├── customers/
│   ├── invoices/
│   ├── products/
│   ├── manage.py
│   └── db.sqlite3
│
└── frontend/
    ├── public/
    ├── src/
    │   ├── api/
    │   ├── assets/
    │   ├── components/
    │   ├── App.jsx
    │   ├── App.css
    │   └── index.css
    ├── package.json
    └── vite.config.js
```

## ⚙️ Installation and Setup

### Prerequisites
- Python 3.10+
- Node.js and npm
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Smart_Billing.git
cd Smart_Billing
```

### 2. Backend Setup

Navigate to the backend folder:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install required packages:

```bash
python -m pip install django djangorestframework djangorestframework-simplejwt django-cors-headers
```

Apply database migrations:

```bash
python manage.py migrate
```

Create an admin user:

```bash
python manage.py createsuperuser
```

Start the backend server:

```bash
python manage.py runserver
```

Backend URL: `http://127.0.0.1:8000/`

### 3. Frontend Setup

Open another terminal and navigate to the frontend folder:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL: `http://localhost:5173/`

## 🔗 API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/token/` | Obtain JWT tokens |
| POST | `/api/token/refresh/` | Refresh access token |

### Products

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/products/` | Retrieve all products |
| POST | `/api/products/` | Add a product |
| GET | `/api/products/{id}/` | Retrieve a product |
| PUT/PATCH | `/api/products/{id}/` | Update a product |
| DELETE | `/api/products/{id}/` | Delete a product |
| POST | `/api/products/{id}/add-stock/` | Increase product stock |
| POST | `/api/products/{id}/reduce-stock/` | Decrease product stock |

### Customers

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/customers/` | Retrieve all customers |
| POST | `/api/customers/` | Add a customer |
| GET | `/api/customers/{id}/` | Retrieve customer details |
| PUT/PATCH | `/api/customers/{id}/` | Update customer details |
| DELETE | `/api/customers/{id}/` | Delete a customer |
| GET | `/api/customers/?phone={number}` | Search customers by phone number |

### Invoices

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/invoices/` | Retrieve invoices |
| POST | `/api/invoices/` | Create an invoice |
| GET | `/api/invoices/{id}/` | Retrieve invoice details |

## 🔐 Authentication

The application uses JWT-based authentication through Django REST Framework Simple JWT. After successful login, the frontend uses access tokens to authenticate API requests.

## 📊 Analytics

The Analytics dashboard includes visual representations of:
- Weekly revenue
- Daily revenue breakdown
- Payment method distribution
- Invoice and order statistics

*Note: The current analytics screen uses sample data for its charts and displayed statistics.*

## 🔮 Future Enhancements

- Connect analytics to live invoice data.
- Improve frontend inventory management and stock alerts.
- Add customer selection during billing.
- Add invoice history and downloadable invoice reports.
- Configure cloud database and production deployment.

## 👩‍💻 Author

**Gayatri Fegade**

GitHub: [https://github.com/gayatrifegde/](https://github.com/gayatrifegde/)

---

⭐ If you find this project useful, consider giving it a star!
