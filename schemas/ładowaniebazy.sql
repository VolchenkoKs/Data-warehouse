USE CARSHARING;
GO
BULK INSERT Customer
	FROM 'C:\sem5\HD\lab6\vs\data_t1\customers.bulk'
	WITH 
	(
		FIELDTERMINATOR = '|',
		ROWTERMINATOR = '\n',
		FIRSTROW = 1,
		CODEPAGE = '65001',  -- UTF-8
		TABLOCK

	);
GO

BULK INSERT Promotion
	FROM 'C:\sem5\HD\lab6\vs\data_t1\promotions.bulk'
	WITH 
	(
		FIELDTERMINATOR = '|',
		ROWTERMINATOR = '\n',
		FIRSTROW = 1,
		CODEPAGE = '65001',  -- UTF-8
		TABLOCK

	);
GO

BULK INSERT Supplier

	FROM 'C:\sem5\HD\lab6\vs\data_t1\suppliers.bulk'
	WITH 
	(
		FIELDTERMINATOR = '|',
		ROWTERMINATOR = '\n',
		FIRSTROW = 1,
		CODEPAGE = '65001',  -- UTF-8
		TABLOCK

	);
GO

BULK INSERT City_Branch

	FROM 'C:\sem5\HD\lab6\vs\data_t1\city_branches.bulk'
	WITH 
	(
		FIELDTERMINATOR = '|',
		ROWTERMINATOR = '\n',
		FIRSTROW = 1,
		CODEPAGE = '65001',  -- UTF-8
		TABLOCK

	);
GO

BULK INSERT Fleet_Manager
	FROM 'C:\sem5\HD\lab6\vs\data_t1\managers.bulk'
	WITH 
	(
		FIELDTERMINATOR = '|',
		ROWTERMINATOR = '\n',
		FIRSTROW = 1,
		CODEPAGE = '65001',  -- UTF-8
		TABLOCK

	);
GO

BULK INSERT Vehicle
	FROM 'C:\sem5\HD\lab6\vs\data_t1\vehicles.bulk'
	WITH 
	(
		FIELDTERMINATOR = '|',
		ROWTERMINATOR = '\n',
		FIRSTROW = 1,
		CODEPAGE = '65001',  -- UTF-8
		TABLOCK

	);
GO

BULK INSERT Rental
	FROM 'C:\sem5\HD\lab6\vs\data_t1\rentals.bulk'
	WITH 
	(
		FIELDTERMINATOR = '|',
		ROWTERMINATOR = '\n',
		FIRSTROW = 1,
		CODEPAGE = '65001',  -- UTF-8
		TABLOCK

	);
GO

BULK INSERT Payment
	FROM 'C:\sem5\HD\lab6\vs\data_t1\payments.bulk'
	WITH 
	(
		FIELDTERMINATOR = '|',
		ROWTERMINATOR = '\n',
		FIRSTROW = 1,
		CODEPAGE = '65001',  -- UTF-8
		TABLOCK

	);
GO

