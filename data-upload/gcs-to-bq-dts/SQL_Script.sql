-- TRUNCATE TABLE `YOUR-OWN-PROJECT-ID.demo_dataset.customers`;

CREATE TABLE `YOUR-OWN-PROJECT-ID.demo_dataset.customers`
	(
	  customer_id INT64,
	  name STRING,
	  email STRING,
	  region STRING,
	  signup_date DATE,
	  is_premium BOOL
	);

SELECT * FROM `YOUR-OWN-PROJECT-ID.demo_dataset.customers`;
