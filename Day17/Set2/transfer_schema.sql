CREATE DATABASE BankDB;
GO

USE BankDB;
GO

CREATE TABLE Accounts (
    account_id INT PRIMARY KEY,
    account_holder VARCHAR(100),
    balance DECIMAL(12,2) NOT NULL
);

INSERT INTO Accounts VALUES
(1, 'Arun', 50000),
(2, 'Priya', 30000),
(3, 'Rahul', 40000);

GO

CREATE PROCEDURE usp_Transfer

    @from_id INT,
    @to_id INT,
    @amount DECIMAL(12,2)

AS
BEGIN

    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    BEGIN TRY

        BEGIN TRANSACTION;

        UPDATE Accounts
        SET balance = balance - @amount
        WHERE account_id = @from_id
        AND balance >= @amount;

        IF @@ROWCOUNT = 0
            THROW 50001, 'Insufficient balance', 1;

        UPDATE Accounts
        SET balance = balance + @amount
        WHERE account_id = @to_id;

        IF @@ROWCOUNT = 0
            THROW 50002, 'Target account not found', 1;

        COMMIT TRANSACTION;

        PRINT 'Transfer successful';

    END TRY

    BEGIN CATCH

        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        THROW;

    END CATCH

END;
GO
