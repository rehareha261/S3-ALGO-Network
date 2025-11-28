from tool import valid_ip


class Computer:
    def __init__(self, ip, name=None, computer_type=None):
        self.ip = valid_ip(ip)
        self.name = name
        self.computer_type = computer_type
        self.page = []
        self.dns_cache = {}  # Cache DNS ajouté

    def __str__(self):
        if self.computer_type and str(self.computer_type) == 'server':
            view = f"{self.ip}\n{self.name}"
            for page in self.page:
                view += f"\n{page}"
            return view
        return f"PC: {str(self.name).capitalize()}"

    def resolve_domain(self, domain):
        """Resolve a domain name using DNS cache if possible."""
        if domain in self.dns_cache:
            return self.dns_cache[domain]
        else:
            resolved_ip = self.query_dns(domain)
            self.dns_cache[domain] = resolved_ip
            return resolved_ip

    def query_dns(self, domain):
        """Mock function to query DNS server."""
        # This function simulates a DNS query to convert a domain to an IP
        # For now, return a dummy IP address
        return "93.184.216.34"  # Example.com IP (for demonstration)

    def clear_dns_cache(self):
        """Clear the DNS cache."""
        self.dns_cache.clear()