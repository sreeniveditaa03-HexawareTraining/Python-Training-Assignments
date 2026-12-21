import threading
from queue import Queue
import time


queue = Queue()


# Producer
def producer():

    for i in range(1, 6):

        print("Producing:", i)

        queue.put(i)

        time.sleep(1)


# Consumer
def consumer():

    while True:

        item = queue.get()

        if item is None:
            queue.task_done()
            break

        print("Consuming:", item)

        queue.task_done()


if __name__ == "__main__":

    producer_thread = threading.Thread(
        target=producer
    )

    consumer_thread = threading.Thread(
        target=consumer
    )

    consumer_thread.start()

    producer_thread.start()

    producer_thread.join()

    queue.put(None)

    queue.join()

    consumer_thread.join()

    print("Processing completed")
