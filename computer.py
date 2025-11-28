from tool import valid_ip
import time


class Computer:
    def __init__(self, ip, name=None, computer_type=None, cache_duration=300):
        self.ip = valid_ip(ip)
        self.name = name
        self.computer_type = computer_type
        self.page = []
        self.cache = {}
        self.cache_duration = cache_duration

    def __str__(self):
        if self.computer_type and str(self.computer_type) == 'server':
            view = f"{self.ip}\n{self.name}"
            for page in self.page:
                view += f"\n{page}"
            return view
        return f"PC: {str(self.name).capitalize()}"

    def resolve(self, domain):
        if domain in self.cache:
            if time.time() - self.cache[domain]['timestamp'] < self.cache_duration:
                print(f"Cache hit for {domain}: {self.cache[domain]['ip']}")
                return self.cache[domain]['ip']
            else:
                del self.cache[domain]

        ip_address = self.query_dns_server(domain)
        self.cache[domain] = {'ip': ip_address, 'timestamp': time.time()}
        return ip_address

    def query_dns_server(self, domain):
        print(f"Querying DNS server for {domain}")
        # Simulate DNS resolution
        return "93.184.216.34"