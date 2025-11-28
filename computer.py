from tool import valid_ip
import dns.resolver
import time

class Computer:
    def __init__(self, ip, name=None, computer_type=None):
        self.ip = valid_ip(ip)
        self.name = name
        self.computer_type = computer_type
        self.page = []
        self.dns_cache = {}

    def __str__(self):
        if self.computer_type and str(self.computer_type) == 'server':
            view = f"{self.ip}\n{self.name}"
            for page in self.page:
                view += f"\n{page}"
            return view
        return f"PC: {str(self.name).capitalize()}"

    def resolve_domain(self, domain_name):
        """Resolve a domain name using DNS and cache the result."""
        current_time = time.time()
        
        # Check if the domain is in cache and the cache is still valid
        if domain_name in self.dns_cache:
            ip, timestamp = self.dns_cache[domain_name]
            if current_time - timestamp < 3600:  # Cache timeout of 1 hour
                return ip
        
        # Resolve the domain if not in cache or cache expired
        try:
            resolver = dns.resolver.Resolver()
            answer = resolver.resolve(domain_name, 'A')
            ip = answer[0].to_text()
            self.dns_cache[domain_name] = (ip, current_time)
            return ip
        except Exception as e:
            print(f"DNS resolution error: {e}")
            return None