# Django Product API - Complete REST API with JWT Authentication

A comprehensive Django REST Framework API featuring JWT authentication, role-based access control, and complete CRUD operations for product management.

## Features

### Core Features
- ✅ JWT-based authentication system
- ✅ Role-based access control (Admin & User roles)
- ✅ Complete CRUD operations for products
- ✅ Soft delete functionality
- ✅ Advanced filtering and search
- ✅ Pagination support
- ✅ Excel export functionality
- ✅ Bulk product creation

### Technical Highlights
- Django 5.2.7
- Django REST Framework 3.16.1
- JWT Authentication with djangorestframework-simplejwt
- PostgreSQL Database
- Environment-based configuration with python-decouple
- PEP 8 compliant code

## Setup Instructions

### Prerequisites
- Python 3.11+
- pip package manager
- PostgreSQL database

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd <project-directory>
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

Or using uv:
```bash
uv sync
```

3. **Configure environment variables**

Copy the example environment file and configure your PostgreSQL database credentials:

```bash
cp .env.example .env
```

Then edit the `.env` file with your actual database credentials:

```env
PGDATABASE=your_database_name
PGUSER=your_database_user
PGPASSWORD=your_database_password
PGHOST=localhost
PGPORT=5432
```

**Note:** The application uses these environment variables for PostgreSQL database configuration. Make sure your PostgreSQL server is running and the database exists before running migrations.

4. **Run migrations**
```bash
python manage.py migrate
```

5. **Create test data (optional)**
```bash
python manage.py create_test_data
```

This creates:
- Admin user: `admin` / `admin123`
- Regular user: `testuser` / `user123`
- 10 sample products

6. **Run the development server**
```bash
python manage.py runserver 0.0.0.0:8000
```

7. **Access the API**
- API Base URL: `http://localhost:8000/api/`
- Admin Panel: `http://localhost:8000/admin/`

## API Documentation

### Base URL
```
http://localhost:8000/api/
```

### Authentication Endpoints

#### 1. User Registration
```http
POST /api/auth/register/
```

**Request Body:**
```json
{
  "username": "johndoe",
  "email": "john@example.com",
  "password": "SecurePass123!",
  "password2": "SecurePass123!",
  "first_name": "John",
  "last_name": "Doe"
}
```

**Response:**
```json
{
  "user": {
    "id": 1,
    "username": "johndoe",
    "email": "john@example.com",
    "role": "user",
    "first_name": "John",
    "last_name": "Doe",
    "is_active": true
  },
  "message": "User registered successfully"
}
```

**Note:** All new registrations automatically receive the `user` role. Only existing admins can promote users to admin role via the Django admin panel at `/admin/`.

#### 2. User Login
```http
POST /api/auth/login/
```

**Request Body:**
```json
{
  "username": "admin",
  "password": "admin123"
}
```

**Response:**
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

#### 3. Token Refresh
```http
POST /api/auth/token/refresh/
```

**Request Body:**
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Product Endpoints

**Note:** All product endpoints require authentication. Include the JWT token in the Authorization header:
```
Authorization: Bearer <access_token>
```

#### 1. List All Products (with Pagination, Filtering, Sorting)
```http
GET /api/products/
```

**Query Parameters:**
- `page` - Page number (default: 1)
- `page_size` - Items per page (default: 10)
- `title` - Filter by title (case-insensitive)
- `description` - Filter by description (case-insensitive)
- `price_min` - Minimum price filter
- `price_max` - Maximum price filter
- `is_active` - Filter by active status (true/false)
- `ordering` - Sort by field (e.g., `-created_on`, `price`, `-updated_on`)
- `search` - Search in title and description

**Examples:**
```
GET /api/products/?page=1&page_size=5
GET /api/products/?title=laptop
GET /api/products/?price_min=50&price_max=500
GET /api/products/?ordering=-created_on
GET /api/products/?search=wireless
```

**Response:**
```json
{
  "count": 10,
  "next": "http://localhost:8000/api/products/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Laptop Pro 15",
      "description": "High-performance laptop with 16GB RAM and 512GB SSD",
      "price": "1299.99",
      "discount": "10.00",
      "image": null,
      "ssn": "PROD-001",
      "is_active": true,
      "created_on": "2025-10-18T07:45:25.123456Z",
      "updated_on": "2025-10-18T07:45:25.123456Z"
    }
  ]
}
```

#### 2. Get Single Product
```http
GET /api/products/{id}/
```

**Response:** Same as single product object above

#### 3. Create Product (Admin Only)
```http
POST /api/products/
```

**Request Body:**
```json
{
  "title": "New Product",
  "description": "Product description",
  "price": "99.99",
  "discount": "5.00",
  "ssn": "PROD-UNIQUE-001",
  "image": null
}
```

**Response:** Created product object (201 Created)

#### 4. Update Product - Full Update (Admin Only)
```http
PUT /api/products/{id}/
```

**Request Body:** Same as create, all fields required

#### 5. Update Product - Partial Update (Admin Only)
```http
PATCH /api/products/{id}/
```

**Request Body:** Only fields to update
```json
{
  "price": "89.99",
  "discount": "10.00"
}
```

#### 6. Delete Product - Soft Delete (Admin Only)
```http
DELETE /api/products/{id}/
```

**Response:**
```json
{
  "message": "Product deleted successfully (soft delete)"
}
```

**Note:** This sets `is_active` to `false` instead of deleting the record.

#### 7. Disable Product (Admin Only)
```http
POST /api/products/{id}/disable/
```

**Response:**
```json
{
  "message": "Product disabled successfully"
}
```

#### 8. Search Products
```http
GET /api/products/search/?q=keyword
```

**Query Parameters:**
- `q` - Search keyword (searches in title and description)

**Response:** Paginated list of matching products

#### 9. Bulk Create Products (Admin Only)
```http
POST /api/products/bulk_create/
```

**Request Body:**
```json
{
  "products": [
    {
      "title": "Product 1",
      "description": "Description 1",
      "price": "19.99",
      "discount": "0.00",
      "ssn": "BULK-001"
    },
    {
      "title": "Product 2",
      "description": "Description 2",
      "price": "29.99",
      "discount": "5.00",
      "ssn": "BULK-002"
    }
  ]
}
```

**Response:**
```json
{
  "message": "2 products created successfully",
  "products": [...]
}
```

#### 10. Export Products to Excel
```http
GET /api/products/export/
```

**Response:** Excel file download (.xlsx)

## Role-Based Access Control

### Admin Role
- Full CRUD access to all products
- Can create, update, delete, and disable products
- Can perform bulk operations
- Can export data

### User Role
- Read-only access to products
- Can view product lists and details
- Can search and filter products
- Can export data
- Cannot create, update, or delete products

## Database Configuration

The application uses **PostgreSQL** as the database backend. Database credentials are managed through environment variables:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('PGDATABASE'),
        'USER': os.getenv('PGUSER'),
        'PASSWORD': os.getenv('PGPASSWORD'),
        'HOST': os.getenv('PGHOST'),
        'PORT': os.getenv('PGPORT'),
    }
}
```

**Required Environment Variables:**
- `PGDATABASE` - Database name
- `PGUSER` - Database username
- `PGPASSWORD` - Database password
- `PGHOST` - Database host (e.g., localhost)
- `PGPORT` - Database port (default: 5432)

You can set these variables in a `.env` file (see `.env.example`) or export them in your shell.

## Database Models

### User Model
- `username` - Unique username
- `email` - Email address
- `password` - Hashed password
- `role` - User role (admin/user)
- `first_name` - First name
- `last_name` - Last name
- `is_active` - Active status

### Product Model
- `title` - Product title (CharField, max 255)
- `description` - Product description (TextField)
- `price` - Product price (Decimal, max 10 digits, 2 decimal places)
- `discount` - Discount percentage (Decimal, 0-100)
- `image` - Product image (ImageField, optional)
- `ssn` - Unique product identifier (CharField, unique)
- `is_active` - Active status (Boolean, default True)
- `created_on` - Creation timestamp (auto)
- `updated_on` - Last update timestamp (auto)

## Testing the API

### Using cURL

**1. Register a user:**
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser2",
    "email": "test2@example.com",
    "password": "Test123!",
    "password2": "Test123!"
  }'
```

**2. Login:**
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "admin123"
  }'
```

**3. List products (with token):**
```bash
curl -X GET http://localhost:8000/api/products/ \
  -H "Authorization: Bearer <your_access_token>"
```

**4. Create a product (admin only):**
```bash
curl -X POST http://localhost:8000/api/products/ \
  -H "Authorization: Bearer <admin_access_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Test Product",
    "description": "This is a test product",
    "price": "49.99",
    "discount": "10.00",
    "ssn": "TEST-001"
  }'
```

### Using Postman

1. Import the API endpoints
2. Set up environment variables for `base_url` and `token`
3. Use the token from login in Authorization header
4. Test all endpoints with different roles

## Project Structure

```
.
├── accounts/                 # User authentication app
│   ├── migrations/
│   ├── admin.py             # User admin configuration
│   ├── models.py            # Custom User model
│   ├── permissions.py       # Role-based permissions
│   ├── serializers.py       # User serializers
│   ├── urls.py              # Auth endpoints
│   └── views.py             # Auth views
├── products/                # Products app
│   ├── management/
│   │   └── commands/
│   │       └── create_test_data.py  # Test data command
│   ├── migrations/
│   ├── admin.py             # Product admin
│   ├── filters.py           # Product filters
│   ├── models.py            # Product model
│   ├── serializers.py       # Product serializers
│   ├── urls.py              # Product endpoints
│   └── views.py             # Product views
├── product_api/             # Project settings
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL configuration
│   └── wsgi.py
├── manage.py
└── README.md
```

## Code Quality

- Follows PEP 8 style guidelines
- Comprehensive docstrings
- Type hints where applicable
- Clean, modular architecture
- Separation of concerns

## Future Enhancements

### Bonus Features to Implement
1. **Django Signals** - Log all changes to Product table
2. **Rate Limiting** - Throttle API requests
3. **Advanced Filtering** - Date range filters, multiple field search
4. **API Documentation** - Swagger/OpenAPI integration
5. **Unit Tests** - Comprehensive test coverage
6. **Production Deployment** - Docker, Gunicorn, Nginx setup

## Support

For issues or questions, please create an issue in the repository.

## License

This project is created as a practical test demonstration for Crest Infosystems Pvt. Ltd.