CREATE DATABASE CARSHARING;
GO


USE CARSHARING;
GO


CREATE TABLE Customer /*customer*/
(
	CustomerID varchar(11) PRIMARY KEY,
	Customer_Name varchar(15) NOT NULL,
	SURNAME varchar(20) NOT NULL,
	PESEL varchar(11) UNIQUE,
	Age INT,
	Email varchar(100),
	Phone varchar(15),
	RegistrationDate date,
	DriverLicense varchar(15),
);
GO

CREATE TABLE Promotion 
(
	PromotionID INT IDENTITY(1, 1) PRIMARY KEY,
	PromotionCode INT,
	PromotionPercent INT CHECK (PromotionPercent BETWEEN 0 and 100),
	PromotionStatus VARCHAR(10)
);
GO

CREATE TABLE Supplier
(
	SupplierID INT PRIMARY KEY,
	SupplierName varchar(100),
	Email varchar(100),
	Phone varchar(20),
	Country varchar(50)
);
GO
CREATE TABLE City_Branch 
(
	BranchID INT IDENTITY(1, 1) PRIMARY KEY,
	City varchar(20)
);
GO

CREATE TABLE Fleet_Manager
(
	ManagerID INT IDENTITY(1, 1) PRIMARY KEY,
	Manager_Name varchar(50),
	Surname varchar(20),
	Email varchar (100),
	Phone varchar (20),
	BranchID INT NOT NULL,
	FOREIGN KEY (BranchID) REFERENCES City_Branch(BranchID)
);
GO


CREATE TABLE Vehicle
(
	VehicleID INT IDENTITY (1,1) PRIMARY KEY,
	Category varchar(20),
	RegistrationNumber varchar (15) UNIQUE,
	VehicalYear INT,
	Mileage INT,
	SupplierID INTEGER NOT NULL,
	BranchID INTEGER NOT NULL,
	FOREIGN KEY (SupplierID) REFERENCES Supplier(SupplierID),
	FOREIGN KEY (BranchID) REFERENCES City_Branch(BranchID)
);
GO

CREATE TABLE Rental
(
	RentalID INT IDENTITY(1,1) PRIMARY KEY,
	StartTIme Datetime NOT NULL,
	EndTime Datetime,
	Duration INT,
	Distance DECIMAL, 
	VehicleID INTEGER,
	CustomerID varchar(11) NOT NULL,
	PromotionID INTEGER,
	FOREIGN KEY (VehicleID) REFERENCES Vehicle(VehicleID),
	FOREIGN KEY (CustomerID) REFERENCES Customer(CustomerID),
	FOREIGN KEY (PromotionID) REFERENCES Promotion(PromotionID)
);
GO

CREATE TABLE Payment
(
	PaymentNumber INT IDENTITY(1, 1) PRIMARY KEY,
	PaymentDate datetime,
	PaymentType varchar(20),
	PaymentAmount decimal(10, 2) CHECK (PaymentAmount >= 0),
	RentalID INT NOT NULL,
	FOREIGN KEY (RentalID) REFERENCES Rental(RentalID)
);
GO

