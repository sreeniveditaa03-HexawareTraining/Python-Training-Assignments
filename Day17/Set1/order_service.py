import pyodbc
from concurrent.futures import ThreadPoolExecutor


# Database Connection
def get_connection():

    return pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost;"
        "DATABASE=OrderManagement;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )


# Order DAO
class OrderDAO:

    # CREATE
    def create_order(self, customer_id, product_id, quantity):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO Orders "
            "(customer_id, product_id, quantity, status) "
            "VALUES (?, ?, ?, ?)",
            customer_id, product_id, quantity, "NEW"
        )

        conn.commit()
        conn.close()

        print("Order created successfully")


    # READ
    def get_order(self, order_id):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM Orders WHERE order_id = ?",
            order_id
        )

        result = cursor.fetchone()

        conn.close()

        return result


    # UPDATE
    def update_order(self, order_id, status):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE Orders SET status = ? WHERE order_id = ?",
            status, order_id
        )

        conn.commit()
        conn.close()

        print("Order updated successfully")


    # DELETE
    def delete_order(self, order_id):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM Orders WHERE order_id = ?",
            order_id
        )

        conn.commit()
        conn.close()

        print("Order deleted successfully")


    # FETCH ALL
    def get_all_orders(self):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM Orders")

        result = cursor.fetchall()

        conn.close()

        return result


# Stored Procedure
def place_order(customer_id, product_id, quantity):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute(
            "{CALL usp_PlaceOrder (?, ?, ?)}",
            customer_id,
            product_id,
            quantity
        )

        conn.commit()

        print("Order placed successfully")

    except Exception as e:

        conn.rollback()
        print("Error:", e)

    finally:
        conn.close()


# SQL Injection Demonstration
def sql_injection_demo():

    conn = get_connection()
    cursor = conn.cursor()

    user_input = "' OR 1=1 --"

    # Unsafe query demonstration
    unsafe_query = (
        "SELECT * FROM Orders WHERE status = '"
        + user_input + "'"
    )

    print("Unsafe query:", unsafe_query)

    # Safe parameterized query
    cursor.execute(
        "SELECT * FROM Orders WHERE status = ?",
        user_input
    )

    print("Safe result:", cursor.fetchall())

    conn.close()


if __name__ == "__main__":

    dao = OrderDAO()

    dao.create_order(101, 1, 2)

    print("Single Order:")
    print(dao.get_order(1))

    dao.update_order(1, "SHIPPED")

    print("All Orders:")
    print(dao.get_all_orders())

    # Concurrent order placement
    with ThreadPoolExecutor(max_workers=5) as executor:

        tasks = [
            executor.submit(place_order, 102, 2, 1)
            for _ in range(5)
        ]

        for task in tasks:
            task.result()

    sql_injection_demo()
