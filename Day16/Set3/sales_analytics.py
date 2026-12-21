from collections import Counter, defaultdict
from statistics import mean


class DataQualityError(Exception):
    pass


# Validate records
def clean_data(records):

    valid_records = []

    for record in records:

        try:

            if record["price"] is None:
                raise DataQualityError(
                    "Missing price for order " +
                    record["order_id"]
                )

            valid_records.append(record)

        except DataQualityError as e:
            print("Data Error:", e)

    return valid_records


# 1. Revenue per Category
def revenue_per_category(records):

    revenue = defaultdict(float)

    for record in records:

        revenue[record["category"]] += (
            record["price"] * record["quantity"]
        )

    return dict(revenue)


# 2. Top N Customers
def top_customers(records, n=3):

    customer_sales = defaultdict(float)

    for record in records:

        customer_sales[record["customer"]] += (
            record["price"] * record["quantity"]
        )

    return sorted(
        customer_sales.items(),
        key=lambda x: x[1],
        reverse=True
    )[:n]


# 3. High and Low Value Orders
def partition_orders(records, threshold=1000):

    high_value = [
        r for r in records
        if r["price"] * r["quantity"] >= threshold
    ]

    low_value = [
        r for r in records
        if r["price"] * r["quantity"] < threshold
    ]

    return high_value, low_value


# 4. Month-wise Sales
def month_wise_sales(records):

    sales = defaultdict(float)

    for record in records:

        month = record["date"][:7]

        sales[month] += (
            record["price"] * record["quantity"]
        )

    return dict(sales)


# 5. Repeat Customers
def repeat_customers(records):

    customer_count = Counter(
        r["customer"] for r in records
    )

    return {
        customer: count
        for customer, count in customer_count.items()
        if count > 1
    }


# 6. Average Basket Value
def average_basket(records):

    order_totals = defaultdict(float)

    for record in records:

        order_totals[record["order_id"]] += (
            record["price"] * record["quantity"]
        )

    return mean(order_totals.values()) if order_totals else 0


# 7. Region -> City -> Order Count
def region_city_grouping(records):

    result = defaultdict(lambda: defaultdict(int))

    for record in records:

        result[record["region"]][record["city"]] += 1

    return {
        region: dict(cities)
        for region, cities in result.items()
    }


if __name__ == "__main__":

    records = [

        {
            "order_id": "O1",
            "customer": "Asha",
            "category": "Books",
            "price": 500,
            "quantity": 2,
            "date": "2026-10-01",
            "region": "South",
            "city": "Chennai"
        },

        {
            "order_id": "O2",
            "customer": "Bala",
            "category": "Electronics",
            "price": 1200,
            "quantity": 1,
            "date": "2026-10-02",
            "region": "South",
            "city": "Chennai"
        },

        {
            "order_id": "O3",
            "customer": "Asha",
            "category": "Books",
            "price": 300,
            "quantity": 1,
            "date": "2026-11-01",
            "region": "West",
            "city": "Pune"
        },

        {
            "order_id": "O4",
            "customer": "Chetan",
            "category": "Electronics",
            "price": None,
            "quantity": 1,
            "date": "2026-11-02",
            "region": "West",
            "city": "Pune"
        }
    ]

    records = clean_data(records)

    print("\nRevenue Per Category:")
    print(revenue_per_category(records))

    print("\nTop Customers:")
    print(top_customers(records))

    print("\nHigh and Low Value Orders:")
    print(partition_orders(records))

    print("\nMonth-wise Sales:")
    print(month_wise_sales(records))

    print("\nRepeat Customers:")
    print(repeat_customers(records))

    print("\nAverage Basket Value:")
    print(average_basket(records))

    print("\nRegion and City Grouping:")
    print(region_city_grouping(records))
