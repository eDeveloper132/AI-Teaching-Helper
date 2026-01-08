# Quickstart: Authentication System

**Feature**: 003-auth-system

## Development Setup
1. Ensure `flask-login` is installed:
   ```bash
   pip install flask-login
   ```

## Testing Authentication
1. **Register**: `POST /api/auth/register` with `email` and `password`.
2. **Login**: `POST /api/auth/login` with credentials.
3. **Verify Protection**: Try to access `POST /api/learn` without logging in; should return 401.
4. **Logout**: `POST /api/auth/logout`.
