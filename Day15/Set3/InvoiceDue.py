
from datetime import datetime, date, timedelta, timezone
from zoneinfo import ZoneInfo
from typing import Optional


# Invoice class
class Invoice:
    def __init__(self, invoice_id, customer, invoice_date, amount):
        self.invoice_id = invoice_id
        self.customer = customer
        self.invoice_date = invoice_date
        self.amount = amount

    def due_date(self):
        return self.invoice_date + timedelta(days=30)

    def overdue_days(self, today):
        days = (today - self.due_date()).days
        return max(0, days)

    def __repr__(self):
        return f"{self.invoice_id}: {self.customer} - Rs.{self.amount}"


# Sample invoices
invoices = [
    Invoice(101, "Asha", date(2026, 10, 1), 10000),
    Invoice(102, "Ravi", date(2026, 11, 1), 15000),
    Invoice(103, "Priya", date(2026, 11, 20), 20000),
    Invoice(104, "John", date(2026, 9, 15), 12000),
    Invoice(105, "Kumar", date(2026, 12, 1), 8000)
]

today = date(2026, 12, 10)


# 1. Calculate due dates and overdue days
print("INVOICE DUE DATE REPORT")

for invoice in invoices:
    print("\nInvoice ID:", invoice.invoice_id)
    print("Customer:", invoice.customer)
    print("Invoice Date:", invoice.invoice_date)
    print("Due Date:", invoice.due_date())
    print("Overdue Days:", invoice.overdue_days(today))


# 2. Time-zone conversion using zoneinfo

utc_time = datetime(
    2026, 12, 10, 10, 30,
    tzinfo=timezone.utc
)

india_time = utc_time.astimezone(
    ZoneInfo("Asia/Kolkata")
)

new_york_time = utc_time.astimezone(
    ZoneInfo("America/New_York")
)

print("\nTIME ZONE CONVERSION")
print("UTC:", utc_time)
print("India:", india_time)
print("New York:", new_york_time)


# Naive versus aware datetime
naive = datetime(2026, 12, 10, 10, 30)

aware = datetime(
    2026, 12, 10, 10, 30,
    tzinfo=timezone.utc
)

print("\nNaive Datetime:", naive)
print("Aware Datetime:", aware)


# 3. Next working day excluding weekends and holidays

def next_working_day(current_date, holidays):
    next_day = current_date + timedelta(days=1)

    while next_day.weekday() >= 5 or next_day in holidays:
        next_day += timedelta(days=1)

    return next_day


holidays = {
    date(2026, 12, 11),
    date(2026, 12, 14)
}

start_date = date(2026, 12, 10)

print("\nNext Working Day:")
print(next_working_day(start_date, holidays))


# 4. Optional / None handling

def find_invoice(invoice_id) -> Optional[Invoice]:
    for invoice in invoices:
        if invoice.invoice_id == invoice_id:
            return invoice

    return None


def display_invoice(invoice_id):
    invoice = find_invoice(invoice_id)

    if invoice is None:
        return "Invoice not found"

    return f"Invoice {invoice.invoice_id}: {invoice.customer}"


print("\nINVOICE SEARCH")
print(display_invoice(101))
print(display_invoice(999))


# 5. Sort overdue invoices by overdue days and amount

overdue_invoices = [
    invoice for invoice in invoices
    if invoice.overdue_days(today) > 0
]

sorted_overdue = sorted(
    overdue_invoices,
    key=lambda invoice: (
        -invoice.overdue_days(today),
        -invoice.amount
    )
)

print("\nOVERDUE INVOICES")

for invoice in sorted_overdue:
    print(
        invoice.invoice_id,
        invoice.customer,
        "Overdue:",
        invoice.overdue_days(today),
        "Days",
        "Amount:",
        invoice.amount
    )


# Five time-zone and boundary test cases

print("\nBOUNDARY TEST CASES")

test_cases = [
    datetime(2026, 1, 1, 0, 0, tzinfo=timezone.utc),
    datetime(2026, 6, 1, 12, 0, tzinfo=timezone.utc),
    datetime(2026, 12, 10, 10, 30, tzinfo=timezone.utc),
    datetime(2026, 3, 8, 7, 0, tzinfo=timezone.utc),
    datetime(2026, 11, 1, 6, 0, tzinfo=timezone.utc)
]

for timestamp in test_cases:
    print("\nUTC:", timestamp)
    print(
        "India:",
        timestamp.astimezone(ZoneInfo("Asia/Kolkata"))
    )
    print(
        "New York:",
        timestamp.astimezone(ZoneInfo("America/New_York"))
    )
