use carsharingDW;
GO 

SET IDENTITY_INSERT dbo.DIM_DATE ON;


IF NOT EXISTS (
    SELECT 1
    FROM dbo.DIM_DATE
    WHERE Id_Date = -1
)
BEGIN
    INSERT INTO dbo.DIM_DATE (
        Id_Date,
        Year,
        Month,
        Date,
        MonthNo
    )
    VALUES (
        -1,
        'UNKN',
        'UNKNOWN',
        NULL,
        NULL
    );
END
SET IDENTITY_INSERT dbo.DIM_DATE OFF;

DECLARE @StartDate DATE = '2018-10-01';
DECLARE @EndDate DATE = '2025-10-08';
DECLARE @DateInProcess DATE = @StartDate;

SET LANGUAGE English; 

SET NOCOUNT ON; 

WHILE @DateInProcess <= @EndDate
BEGIN
   
    IF NOT EXISTS (
        SELECT 1
        FROM DIM_DATE
        WHERE Date = @DateInProcess
    )
    BEGIN
        
        INSERT INTO DIM_DATE (
            Year,
            Month,
            Date,
            MonthNo
        )
        VALUES (
            CAST(YEAR(@DateInProcess) AS VARCHAR(4)),    
            DATENAME(MONTH, @DateInProcess),             
            @DateInProcess,                              
            CAST(MONTH(@DateInProcess) AS TINYINT)       
        );
    END
    SET @DateInProcess = DATEADD(DAY, 1, @DateInProcess);
END;

SET NOCOUNT OFF;