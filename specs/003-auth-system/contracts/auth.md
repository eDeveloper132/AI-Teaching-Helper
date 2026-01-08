# API Contracts: Authentication

## Endpoints

### 1. Register
`POST /api/auth/register`

**Input**:
```json
{
  "email": "user@example.com",
  "password": "strongpassword"
}
```

**Output (201 Created)**:
```json
{
  "message": "User created successfully",
  "user_id": "..."
}
```

### 2. Login
`POST /api/auth/login`

**Input**:
```json
{
  "email": "user@example.com",
  "password": "strongpassword"
}
```

**Output (200 OK)**:
```json
{
  "message": "Login successful"
}
```

### 3. Logout
`POST /api/auth/logout`

**Output (200 OK)**:
```json
{
  "message": "Logged out"
}
```
