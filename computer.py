from tool import valid_ip

class Computer:
    def __init__(self, ip, name=None, computer_type=None):
        self.ip = valid_ip(ip)
        self.name = name
        self.computer_type = computer_type
        self.page = []
        self.dns_cache = {}

    def __str__(self):
        if self.computer_type == 'server':
            view = f"{self.ip}\n{self.name}"
            for page in self.page:
                view += f"\n{page}"
            return view
        return f"PC: {str(self.name).capitalize()}"

    def sync_dns_with_peer(self, peer_computer):
        if self.computer_type == 'server' and peer_computer.computer_type == 'server':
            self.dns_cache.update(peer_computer.dns_cache)
            peer_computer.dns_cache.update(self.dns_cache)

    def add_dns_entry(self, domain, ip_address):
        self.dns_cache[domain] = ip_address

    def get_dns_entry(self, domain):
        return self.dns_cache.get(domain)