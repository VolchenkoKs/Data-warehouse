SELECT TOP (1000) [Id_Customer]
      ,[CustomerPESEL]
      ,[NameAndSurname]
      ,[AgeCategory]
      ,[Email]
      ,[Phone]
      ,[RegistrationDate]
      ,[IsRegularCustomer]
      ,[IsCurrent]
      ,[InsertionDate]
      ,[UpdateDate]
  FROM [carsharingDW].[dbo].[DIM_CUSTOMER] where [Id_Customer] = 100105
  -- FROM [carsharingDW].[dbo].[DIM_CUSTOMER] where CustomerPESEL = 17116285367--
