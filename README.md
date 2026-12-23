# OEL API Quality Assessment

## Project Name
DummyJSON Public API

## API URL
https://dummyjson.com/

## Testing Tools
- Python
- Pytest
- Requests
- Pytest HTML
- Postman

## Features
1. Products API
2. Users API
3. Posts API
4. Authentication API

## Testing Types
1. Functional Testing
2. Negative Testing
3. Equivalence Partitioning
4. Boundary Value Analysis
5. API Automation Testing
6. Manual Testing

## Authentication API

Endpoint: POST /auth/login

Required Parameters:
- username
- password

Valid Test Credentials:
- Username: emilys
- Password: emilyspass

Testing Scenarios:
1. Login with valid credentials.
2. Login with invalid password.
3. Login with invalid username.
4. Login with missing username.
5. Login with missing password.