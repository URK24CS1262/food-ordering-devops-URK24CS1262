import subprocess
import sys
import time
import os

services = [
    "user_service.app",
    "restaurant_service.app",
    "menu_service.app",
    "cart_service.app",
    "order_service.app",
    "payment_service.app",
    "tracking_service.app",
    "delivery_service.app",
    "api_gateway.app"
]

processes = []
os.makedirs("logs", exist_ok=True)

try:
    for service in services:
        log = open("logs/" + service.split(".")[0] + ".log", "w")
        process = subprocess.Popen(
            [sys.executable, "-m", service],
            stdout=log,
            stderr=subprocess.STDOUT
        )
        processes.append((service, process, log))
        print(service, "started")
        time.sleep(2)

    print("\nAll 9 services started!")
    print("Gateway: http://127.0.0.1:5000")
    print("Keep this terminal running.")
    print("Press CTRL+C to stop all services.")

    while True:
        for service, process, log in processes:
            if process.poll() is not None:
                print(service, "stopped unexpectedly. Check logs folder.")
        time.sleep(3)

except KeyboardInterrupt:
    print("\nStopping all services...")
    for service, process, log in processes:
        process.terminate()
    for service, process, log in processes:
        process.wait()
        log.close()
    print("All services stopped.")
