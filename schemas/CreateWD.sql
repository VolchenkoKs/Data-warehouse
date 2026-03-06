CREATE DATABASE carsharingDW;
GO

USE [carsharingDW]
GO

CREATE TABLE DIM_DATE(
	Id_Date int IDENTITY(1, 1) PRIMARY KEY,
	Year varchar(4),
	Month varchar(10),
	Date date,
	MonthNo tinyint
)
GO

CREATE TABLE DIM_PROMOTION(
	Id_Promotion int IDENTITY(1, 1) PRIMARY KEY,
	PromotionCode INT,
	PromotionPercentCategory varchar(50),
	Status bit
)
GO

CREATE TABLE DIM_CUSTOMER(
	Id_Customer int IDENTITY(1, 1) PRIMARY KEY,
	CustomerPESEL varchar(11),
	NameAndSurname varchar(100),
	AgeCategory varchar(20),
	Email varchar(30),
	Phone varchar(20),
	RegistrationDate date,
	IsRegularCustomer bit,
	IsCurrent bit,
	InsertionDate datetime,
	UpdateDate datetime
)
GO

CREATE TABLE DIM_BRANCH(
	Id_Branch int IDENTITY(1, 1) PRIMARY KEY,
	BranchName varchar(50),
	City varchar(30),
	Region varchar(30),
	fleetSizeCategory varchar(50),
)
GO

CREATE TABLE DIM_VEHICLE(
	Id_Vehicle int IDENTITY(1, 1) PRIMARY KEY,
	Category varchar(20),
	YearCategory varchar(20),
	MileageCategory varchar(30),
	LicensePlate varchar(50),
	BranchID int,
	Foreign key (BranchID) references DIM_BRANCH(Id_Branch)

)
GO

CREATE TABLE RENTAL_FACT(
	Distance DECIMAL(10, 2),
	Duration DECIMAL(10, 2),
	Profit DECIMAL(10, 4),
	PaymentAmout DECIMAL(10, 2),
	RentalId int IDENTITY(1, 1) PRIMARY KEY,
	Id_Vehicle int foreign key references DIM_VEHICLE,
	Id_Date int foreign key references DIM_DATE,
	Id_Customer int foreign key references DIM_CUSTOMER,
	Id_Promotion int foreign key references DIM_PROMOTION,
)
GO


