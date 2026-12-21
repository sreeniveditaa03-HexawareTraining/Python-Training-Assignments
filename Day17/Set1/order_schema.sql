CREATE DATABASE OrderManagement;
GO

USE OrderManagement;
GO

-- Products table
CREATE TABLE Products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100),
    stock INT NOT NULL CHECK(stock >= 0)
);

-- Orders table
CREATE TABLE Orders (
    order_id INT IDENTITY(1,1) PRIMARY KEY,
    customer_id INT NOT NULL,
    product_id INT FOREIGN KEY REFERENCES Products(product_id),
    quantity INT NOT NULL CHECK(quantity > 0),
    status VARCHAR(30)
);

-- Sample products
INSERT INTO Products VALUES
(1, 'Laptop', 20),
(2, 'Mobile', 30),
(3, 'Keyboard', 50),
(4, 'Mouse', 40);

-- View
CREATE VIEW vw_order_summary AS
SELECT
    o.order_id,
    o.customer_id,
    p.product_name,
    o.quantity,
    o.status
FROM Orders o
JOIN Products p
ON o.product_id = p.product_id;
GO

-- Stored Procedure
CREATE PROCEDURE usp_PlaceOrder
    @customer_id INT,
    @product_id INT,
    @quantity INT
AS
BEGIN

    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    BEGIN TRY

        BEGIN TRANSACTION;

        UPDATE Products
        SET stock = stock - @quantity
        WHERE product_id = @product_id
        AND stock >= @quantity;

        IF @@ROWCOUNT = 0
            THROW 50001, 'Insufficient stock', 1;

        INSERT INTO Orders
        (customer_id, product_id, quantity, status)
        VALUES
        (@customer_id, @product_id, @quantity, 'PLACED');

        COMMIT TRANSACTION;

    END TRY

    BEGIN CATCH

        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        THROW;

    END CATCH

END;
GO
