import psutil
import time

def monitor_cpu(threshold=80, interval=1):
    """
    Continuously monitors CPU usage and prints an alert
    when usage exceeds the specified threshold.
    """
    print("Monitoring CPU usage...\n")

    try:
        while True:
            cpu_usage = psutil.cpu_percent(interval=interval)

            if cpu_usage > threshold:
                print(f"Alert! CPU usage exceeds threshold: {cpu_usage}%")

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")
    except Exception as e:
        print(f"An error occurred during monitoring: {e}")

# Run the monitor with default threshold = 80%
if __name__ == "__main__":
    monitor_cpu(threshold=80, interval=1)