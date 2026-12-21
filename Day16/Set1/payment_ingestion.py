import csv
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation


# Custom Exception Hierarchy
class PaymentError(Exception):
    pass


class ValidationError(PaymentError):
    pass


class ReconciliationError(PaymentError):
    pass


class InvalidAmountError(ValidationError):
    pass


# Custom Context Manager
class AuditLog:
    def __init__(self, filename):
        self.filename = filename

    def __enter__(self):
        self.file = open(self.filename, "a", encoding="utf-8")
        return self

    def write(self, message):
        self.file.write(message + "\n")

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.close()
        return False


# Validate Payment
def validate_payment(row):

    if "payment_id" not in row:
        raise KeyError("payment_id missing")

    if "amount" not in row:
        raise KeyError("amount missing")

    try:
        amount = Decimal(row["amount"])

    except InvalidOperation as exc:
        raise InvalidAmountError("Invalid payment amount") from exc

    if amount <= 0:
        raise InvalidAmountError("Amount must be positive")

    if not row.get("mode"):
        raise ValueError("Payment mode missing")

    return {
        "payment_id": row["payment_id"],
        "amount": amount,
        "mode": row["mode"].upper()
    }


# Process CSV File
def process_payments(filename):

    failures = Counter()
    totals = defaultdict(Decimal)
    successful = []

    with open(filename, "r", newline="") as csvfile, \
            AuditLog("audit.log") as audit:

        reader = csv.DictReader(csvfile)

        for row_number, row in enumerate(reader, start=2):

            try:
                payment = validate_payment(row)

                successful.append(payment)

                totals[payment["mode"]] += payment["amount"]

                audit.write(
                    f"SUCCESS: {payment['payment_id']}"
                )

            except InvalidAmountError as e:
                failures["InvalidAmountError"] += 1
                audit.write(f"ERROR: {e}")

            except KeyError as e:
                failures["KeyError"] += 1
                audit.write(f"ERROR: {e}")

            except ValueError as e:
                failures["ValueError"] += 1
                audit.write(f"ERROR: {e}")

            except PaymentError as e:
                failures["PaymentError"] += 1
                audit.write(f"ERROR: {e}")

    return successful, failures, totals


if __name__ == "__main__":

    successful, failures, totals = process_payments(
        "payments.csv"
    )

    print("\nSuccessful Payments:", len(successful))

    print("\nFailure Summary:")
    print(dict(failures))

    print("\nTotal Amount Per Payment Mode:")

    for mode, amount in totals.items():
        print(mode, amount)
