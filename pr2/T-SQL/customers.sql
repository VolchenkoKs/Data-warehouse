USE carsharingDW;
GO


BEGIN TRANSACTION;

    DECLARE @CurrentDate DATETIME = GETDATE();
    DECLARE @ThreeMonthsAgo DATETIME = DATEADD(MONTH, -3, @CurrentDate);

    IF OBJECT_ID('tempdb..#StagingCustomer') IS NOT NULL DROP TABLE #StagingCustomer;

    SELECT 
        c.PESEL AS CustomerPESEL,
        CAST(CONCAT(c.Customer_Name, ' ', c.SURNAME) AS VARCHAR(100)) AS NameAndSurname,
        CAST(CASE 
            WHEN c.Age BETWEEN 18 AND 25 THEN '18-25'
            WHEN c.Age BETWEEN 26 AND 35 THEN '26-35'
            WHEN c.Age BETWEEN 36 AND 49 THEN '36-49'
            WHEN c.Age BETWEEN 50 AND 64 THEN '50-64'
            WHEN c.Age > 64 THEN 'more than 64'
            ELSE 'Unknown'
        END AS VARCHAR(20)) AS AgeCategory,
        CAST(c.Email AS VARCHAR(30)) AS Email, 
        CAST(c.Phone AS VARCHAR(20)) AS Phone,
        c.RegistrationDate,
        CAST(CASE 
            WHEN (
                SELECT COUNT(*) 
                FROM CARSHARING.dbo.Rental r 
                WHERE r.CustomerID = c.CustomerID 
                AND r.StartTIme >= @ThreeMonthsAgo
            ) >= 5 THEN 1 
            ELSE 0 
        END AS BIT) AS IsRegularCustomer
    INTO #StagingCustomer
    FROM CARSHARING.dbo.Customer c;

    UPDATE dim
    SET 
        IsCurrent = 0,
        UpdateDate = @CurrentDate
    FROM dbo.DIM_CUSTOMER dim
    INNER JOIN #StagingCustomer stg ON dim.CustomerPESEL = stg.CustomerPESEL
    WHERE 
        dim.IsCurrent = 1 
        AND dim.Phone <> stg.Phone;

    INSERT INTO dbo.DIM_CUSTOMER (
        CustomerPESEL, 
        NameAndSurname, 
        AgeCategory, 
        Email, 
        Phone, 
        RegistrationDate, 
        IsRegularCustomer, 
        IsCurrent, 
        InsertionDate, 
        UpdateDate
    )
    SELECT 
        stg.CustomerPESEL, 
        stg.NameAndSurname, 
        stg.AgeCategory, 
        stg.Email, 
        stg.Phone, 
        stg.RegistrationDate, 
        stg.IsRegularCustomer, 
        1 AS IsCurrent,            
        @CurrentDate AS InsertionDate,
        NULL AS UpdateDate
    FROM #StagingCustomer stg
    LEFT JOIN dbo.DIM_CUSTOMER dim 
        ON stg.CustomerPESEL = dim.CustomerPESEL 
        AND dim.IsCurrent = 1
    WHERE 
        dim.Id_Customer IS NULL;
    UPDATE dim
    SET 
        NameAndSurname = stg.NameAndSurname,
        AgeCategory = stg.AgeCategory,
        Email = stg.Email,
        IsRegularCustomer = stg.IsRegularCustomer,
        UpdateDate = @CurrentDate
    FROM dbo.DIM_CUSTOMER dim
    INNER JOIN #StagingCustomer stg ON dim.CustomerPESEL = stg.CustomerPESEL
    WHERE 
        dim.IsCurrent = 1
        AND dim.Phone = stg.Phone
        AND (
            dim.NameAndSurname <> stg.NameAndSurname OR
            dim.AgeCategory <> stg.AgeCategory OR
            dim.Email <> stg.Email OR
            dim.IsRegularCustomer <> stg.IsRegularCustomer
        );

    DROP TABLE #StagingCustomer;

COMMIT TRANSACTION;
GO