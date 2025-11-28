from computer import Computer

class Network:
    def __init__(self):
        self.computers = []

    def add_computer(self, computer):
        self.computers.append(computer)

    def remove_computer(self, ip):
        self.computers = [c for c in self.computers if c.ip != ip]

    def sort_servers_by_load(self):
        servers = filter(lambda c: c.computer_type == 'server', self.computers)
        sorted_servers = sorted(servers, key=lambda s: s.count_pages(), reverse=True)
        return sorted_servers

    def display_sorted_servers(self):
        sorted_servers = self.sort_servers_by_load()
        for server in sorted_servers:
            print(f"Server: {server.name}, Pages: {server.count_pages()}")