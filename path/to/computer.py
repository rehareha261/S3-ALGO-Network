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
        return f"PC: {str(self.name).capitalize()} [{self.ip}]"

def filter_servers(computers, continent=None, min_load=None, max_pages=None):
    filtered = []

    for computer in computers:
        if computer.computer_type != 'server':
            continue

        if continent and computer.name != continent:
            continue

        load = len(computer.page)
        if min_load and load < min_load:
            continue

        if max_pages and load > max_pages:
            continue

        filtered.append(computer)

    return filtered