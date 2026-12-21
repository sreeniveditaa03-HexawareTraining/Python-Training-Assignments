import json

from collections import defaultdict
from itertools import groupby, chain, islice
from functools import reduce
from statistics import mean


# Generator to read logs lazily
def read_logs(filename):

    with open(filename, "r") as file:

        for line in file:

            try:
                record = json.loads(line)

                record["hour"] = record["timestamp"][:13]

                yield record

            except (json.JSONDecodeError, KeyError, TypeError):
                print("Malformed log skipped:", line.strip())


def analyze_logs(filename):

    records = list(read_logs(filename))

    # Extract errors
    errors = [
        record for record in records
        if record.get("level") == "ERROR"
    ]

    # Error count per hour
    hourly_errors = {}

    sorted_errors = sorted(
        errors,
        key=lambda x: x["hour"]
    )

    for hour, group in groupby(
        sorted_errors,
        key=lambda x: x["hour"]
    ):

        hourly_errors[hour] = sum(1 for _ in group)

    # First 10 errors using islice and chain
    first_ten = list(
        islice(chain(errors), 10)
    )

    # Group errors by service
    service_errors = defaultdict(list)

    for error in errors:
        service_errors[error["service"]].append(error)

    # Average response time per service
    average_response = {
        service: mean(
            item["response_ms"] for item in values
        )
        for service, values in service_errors.items()
    }

    # Maximum response time using reduce
    response_times = [
        record["response_ms"]
        for record in records
    ]

    max_reduce = reduce(
        lambda a, b: max(a, b),
        response_times,
        0
    )

    # Built-in max
    max_builtin = max(response_times, default=0)

    print("\nErrors Per Hour:")
    print(hourly_errors)

    print("\nFirst 10 Errors:")
    print(first_ten)

    print("\nErrors Grouped By Service:")
    print(dict(service_errors))

    print("\nAverage Response Time:")
    print(average_response)

    print("\nMaximum Response Time:")
    print("Reduce:", max_reduce)
    print("Built-in max:", max_builtin)


if __name__ == "__main__":
    analyze_logs("app.log")
