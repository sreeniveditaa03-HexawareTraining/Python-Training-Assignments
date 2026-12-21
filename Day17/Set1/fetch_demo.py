from order_service import get_connection

conn = get_connection()

cursor = conn.cursor()

cursor.execute("SELECT * FROM vw_order_summary")

# Fetch one record
print("FETCH ONE:")
print(cursor.fetchone())

# Fetch five records
print("\nFETCH MANY:")
print(cursor.fetchmany(5))

# Fetch remaining records
print("\nFETCH ALL:")
print(cursor.fetchall())

conn.close()
