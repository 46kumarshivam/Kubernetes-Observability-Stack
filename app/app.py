import time
import random
from prometheus_client import start_http_server, Counter

error_counter = Counter('app_errors_total', 'Total number of errors')

start_http_server(8000)

while True:
    if random.randint(1, 5) == 3:
        print("ERROR: Database connection failed", flush=True)
        error_counter.inc()
    else:
        print("INFO: Service is running fine", flush=True)

    time.sleep(3)