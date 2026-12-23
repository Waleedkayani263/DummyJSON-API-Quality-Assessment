# PART A — TEST PLAN

## 1. Project Information

**Project Name:** DummyJSON API Quality Assessment

**API URL:** https://dummyjson.com/

**Testing Type:** API Testing

**Testing Tools:** Python, Pytest, Requests, Pytest-HTML and Postman.

## 2. Testing Objectives

The main objective of this project is to evaluate the quality and functionality of the DummyJSON public API. Testing will verify whether API endpoints return correct responses, handle valid and invalid inputs, and work according to their documented behavior.

## 3. Scope of Testing

The following features will be tested:

1. Products API – Retrieve and search products.
2. Users API – Retrieve user information.
3. Posts API – Retrieve posts.
4. Authentication API – Test login with valid and invalid credentials.
5. Negative Testing – Test invalid IDs and incorrect input values.

## 4. Out of Scope

- Security penetration testing.
- Load and stress testing.
- Real payment processing.
- Database security testing.
- Testing private or restricted endpoints.

## 5. Testing Risks

1. The API server may temporarily become unavailable.
2. API response times may vary depending on server conditions.
3. Sample API data or documented behavior may change.

## 6. Testing Approach

**Manual Testing:** API endpoints will be tested manually using a web browser and Postman.

**Automation Testing:** Python, Pytest and Requests will be used to automate API test cases.

**API Testing:** Postman will be used to send GET and POST requests and validate API responses.

**Test Design:** Equivalence Partitioning (EP) and Boundary Value Analysis (BVA) will be applied to selected input fields.

## 7. Pass/Fail Criteria

**Pass:** A test case will pass when the actual API response matches the expected result, including the required status code and response data.

**Fail:** A test case will fail when the actual response does not meet the expected result.

## 8. Completion Criteria

Testing will be considered complete when at least 15 test cases have been designed and executed, 15 automated tests have been implemented, Postman testing has been completed, and the results have been documented in the final report.