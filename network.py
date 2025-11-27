import time
from computer import Computer

class Network:
    def __init__(self):
        self.computers = []
        self.connections = {}
        self.slow_connection_threshold = 100  # Threshold in milliseconds

    def add_computer(self, computer):
        if computer not in self.computers:
            self.computers.append(computer)

    def connect(self, from_ip, to_ip, latency):
        if not self.is_connected(from_ip, to_ip):
            self.connections[(from_ip, to_ip)] = latency
            self.log_network_change(f"Connected {from_ip} to {to_ip} with latency {latency}ms")
            self.check_for_slow_connection(from_ip, to_ip, latency)

    def is_connected(self, from_ip, to_ip):
        return (from_ip, to_ip) in self.connections

    def log_network_change(self, message):
        with open("network_changes.log", "a") as log_file:
            log_file.write(f"{time.ctime()}: {message}\n")

    def check_for_slow_connection(self, from_ip, to_ip, latency):
        if latency > self.slow_connection_threshold:
            self.notify_slow_connection(from_ip, to_ip, latency)

    def notify_slow_connection(self, from_ip, to_ip, latency):
        # Simple console notification; this can be replaced with other forms of notification
        color = 'red' if latency > self.slow_connection_threshold * 1.5 else 'orange'
        print(f"Slow connection detected between {from_ip} and {to_ip}: {latency}ms (color: {color})")

    def disconnect(self, from_ip, to_ip):
        if self.is_connected(from_ip, to_ip):
            del self.connections[(from_ip, to_ip)]
            self.log_network_change(f"Disconnected {from_ip} from {to_ip}")

# Existing methods and other classes ...