#  Finance Backend API

A Django REST Framework backend for a finance dashboard system featuring **JWT authentication, role-based access control, financial record management, and analytics APIs**.


##  Features

 JWT Authentication (Login/Register)
 Role-Based Access Control (ADMIN, ANALYST, VIEWER)
 Financial Records CRUD
 Dashboard Analytics (Income, Expense, Net Balance)
 Filtering, Search, Ordering
 Pagination Support
 Input Validation & Error Handling


## 🛠 Tech Stack

 Django
 Django REST Framework
 SQLite (default DB)
 SimpleJWT



##  Setup Instructions

```bash
# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Run server
python manage.py runserver
```


##  Authentication Flow

1. Register user:

```
POST /api/users/register/
```

2. Login:

```
POST /api/users/login/
```

Response:

```json
{
  "access": "your_access_token",
  "refresh": "your_refresh_token"
}
```

3. Use token:

```
Authorization: Bearer <access_token>
```

---

##  API Endpoints

###  Auth

 POST `/api/users/register/`
 POST `/api/users/login/`


###  Financial Records

 GET `/api/records/`
 POST `/api/records/`
 GET `/api/records/{id}/`
 PUT `/api/records/{id}/`
 DELETE `/api/records/{id}/`

####  Query Features

 Filter → `?type=INCOME`
 Search → `?search=salary`
 Ordering → `?ordering=-amount`

###  Dashboard

 GET `/api/dashboard/`

#### Example Response:

```json
{
  "total_income": 6000,
  "total_expense": 1000,
  "net_balance": 5000
}
```

---

##  Roles & Permissions

| Role    | Permissions             |
| ------- | ----------------------- |
| VIEWER  | Read-only access        |
| ANALYST | Read + Dashboard access |
| ADMIN   | Full CRUD access        |

---

##  Important Security Design

 Roles are **NOT controlled by client input**
 Role is assigned and enforced at backend level
 Only ADMIN users can create/update/delete records
 VIEWER users cannot modify any data



##  Assumptions

 JWT authentication is used
 Each user accesses only their own records
 Roles are predefined: ADMIN, ANALYST, VIEWER
 Inactive users cannot log in
 Admin role is assigned manually (not via public API)



##  Data Modeling

 `User` extends Django `AbstractUser` with a `role` field
 `FinancialRecord` is linked to `User` via ForeignKey
 Ensures strict user-level data isolation
 Role-based permissions enforced via custom DRF permissions



## ❗ Error Handling

| Status Code | Meaning      |
| ----------- | ------------ |
| 400         | Bad Request  |
| 401         | Unauthorized |
| 403         | Forbidden    |
| 404         | Not Found    |

Example:

```json
{
  "detail": "You do not have permission to perform this action."
}
```

---

##  Testing the API

Use curl or Postman:

Example:

```bash
curl -X GET http://127.0.0.1:8000/api/records/ \
-H "Authorization: Bearer <token>"
```



##  Notes

 Uses SQLite for simplicity
 Designed for clarity over complexity
 Focus on backend architecture and access control



##  Author

Mohd Maaz

Backend Developer | Django | REST APIs
