import threading
import time

from concurrent.futures import (
    ThreadPoolExecutor,
    ProcessPoolExecutor
)


# Shared Variable
balance = 0

# Lock
lock = threading.Lock()


# Race Condition
def unsafe_increment():

    global balance

    for _ in range(10000):

        balance += 1


# Synchronization using Lock
def safe_increment():

    global balance

    for _ in range(10000):

        with lock:

            balance += 1


# CPU Intensive Task
def calculate_square(n):

    return sum(i * i for i in range(n))


# Thread Pool
def thread_pool_demo():

    start = time.time()

    with ThreadPoolExecutor(max_workers=4) as executor:

        results = list(
            executor.map(
                calculate_square,
                [300000] * 4
            )
        )

    end = time.time()

    print("Thread Pool Time:", end - start)


# Process Pool
def process_pool_demo():

    start = time.time()

    with ProcessPoolExecutor(max_workers=4) as executor:

        results = list(
            executor.map(
                calculate_square,
                [300000] * 4
            )
        )

    end = time.time()

    print("Process Pool Time:", end - start)


if __name__ == "__main__":

    # Race condition demonstration
    balance = 0

    threads = []

    for i in range(4):

        t = threading.Thread(
            target=unsafe_increment
        )

        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("Unsafe Balance:", balance)


    # Lock demonstration
    balance = 0

    threads = []

    for i in range(4):

        t = threading.Thread(
            target=safe_increment
        )

        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("Safe Balance:", balance)


    # Thread Pool
    thread_pool_demo()


    # Process Pool
    process_pool_demo()
