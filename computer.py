from tool import valid_ip


class Computer:
    def __init__(self, ip, name=None, computer_type=None):
        self.ip = valid_ip(ip)
        self.name = name
        self.computer_type = computer_type
        self.page = []

    def __str__(self):
        if self.computer_type and str(self.computer_type) == 'server':
            view = f"{self.ip}\n{self.name}"
            for page in self.page:
                view += f"\n{page}"
            return view
        return f"PC: {str(self.name).capitalize()} | IP: {self.ip}"

    def request_dns(self, network, domain):
        return network.resolve_dns(domain)

# Note: The rest of the class remains unchanged.