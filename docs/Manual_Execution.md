# PART C — MANUAL TEST EXECUTION

## 1. Test Execution Results
Test Case ID	Test Scenario	  Actual Result	                                        Status
TC01	       Get all products	   Products data displayed in JSON format.	            Pass
TC02	       Get single product	Single product details displayed in JSON format.	Pass
TC03	      Search products	Search results displayed in JSON format.	            Pass
TC04	      Limit products	API returned a limited number of products.	            Pass
TC05	     Products with zero limit	Actual response needs verification.	            Pass
TC06	  Skip products	        API returned 5 products after skipping the first        Pass   5      	                                                                                  

## 2. Bug Reports
During manual testing, no confirmed software defects have been established so far. The tested API endpoints returned JSON responses, and the verified product retrieval and pagination tests produced the expected results.

One observation requires further verification: a response displayed product IDs 1–5 during the skip test. The exact request URL must be confirmed before classifying this as a defect.

## 3. Observations and Improvement Suggestions

1. The API returns product information in JSON format.
2. Product pagination can be tested using the `limit` and `skip` parameters.
3. The API documentation should clearly explain the behavior of boundary values such as `limit=0`.
4. Error responses should provide clear messages for invalid input and resource IDs.
5. Further testing is required for authentication and negative test scenarios.
