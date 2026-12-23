# PART B — TEST CASE DESIGN

## 1. Test Case Overview
The purpose of test case design is to verify the functionality of the DummyJSON API using valid and invalid inputs. Each test case includes test steps, test data, and expected results.

## 2. Functional Test Cases
ID	Test case title	Steps	Test data	        Expected result
TC01	Get all products	Send GET request	/products	Status 200 and products list returned
TC02	Get single product	Send GET request	/products/1	Product with ID 1 returned
TC03	Search products	Send GET request	q=phone	Matching products returned
TC04	Limit products	Send GET request	limit=5	Maximum 5 products returned
TC05	Get all products using zero limit	Send GET request	limit=0	All available products    returned
TC06	Skip products	Send GET request	limit=5&skip=5	Five products returned after skipping first five
TC07	Get all users	Send GET request	/users	Users list returned
TC08	Get single user	Send GET request	/users/1	User with ID 1 returned
TC09	Get all posts	Send GET request	/posts	Posts list returned
TC10	Get single post	Send GET request	/posts/1	Post with ID 1 returned
TC11	Login with valid credentials	Send POST request	emilys / emilyspass	Status 200 and authentication tokens returned
TC12	Login with invalid password	Send POST request	emilys / wrong123	Authentication rejected
TC13	Login without password	Send POST request	Username: emilys, password missing	Error response returned
TC14	Get product with invalid ID	Send GET request	/products/99999	Product not found error returned
TC15	Add a new product	Send POST request	Title: Test Laptop	Created product response returned with an ID

## 3. Negative Test Cases
Test ID 	Input	                Expected result
TC12	   Incorrect password	    Authentication error
TC13	   Missing password	        Validation error
TC14	   Non-existing product ID	Product not found error

## 4. Equivalence Partitioning (EP)
**Field 1: Products Limit**

Partition	          Test data	              Expected behavior
Zero limit	            0	                 All products returned
Positive limit	     1, 5, 10	             Requested number of products returned
Negative limit	       -1	                 Observe and document API behavior
Non-numeric limit	   abc	                 Observe and document API behavior

**Field 2: Products Skip**

Partition	         Test data	    Expected behavior
Zero skip	           0	        No products skipped
Positive skip	    1, 5, 10	    Requested number of products skipped
Negative skip	      -1	        Observe and document API behavior
Non-numeric skip	  abc	        Observe and document API behavior

## 5. Boundary Value Analysis (BVA)
**Field 1: Limit**

Test value	   Purpose
0	          Zero boundary
1	          Minimum positive value
2	          Value just above 1

**Field 2: Skip**

Test value	Purpose
0	Minimum valid value
1	Value just above 0
2	Value just above 1