USE CARSHARING;
GO
BULK INSERT Customer
	FROM 'C:\sem5\HD\lab6\vs\data_t2\customers2.bulk'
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
	FROM 'C:\sem5\HD\lab6\vs\data_t2\promotions2.bulk'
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

	FROM 'C:\sem5\HD\lab6\vs\data_t2\suppliers2.bulk'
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

	FROM 'C:\sem5\HD\lab6\vs\data_t2\city_branches2.bulk'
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
	FROM 'C:\sem5\HD\lab6\vs\data_t2\managers2.bulk'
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
	FROM 'C:\sem5\HD\lab6\vs\data_t2\vehicles2.bulk'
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
	FROM 'C:\sem5\HD\lab6\vs\data_t2\rentals2.bulk'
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
	FROM 'C:\sem5\HD\lab6\vs\data_t2\payments2.bulk'
	WITH 
	(
		FIELDTERMINATOR = '|',
		ROWTERMINATOR = '\n',
		FIRSTROW = 1,
		CODEPAGE = '65001',  -- UTF-8
		TABLOCK

	);
GO

