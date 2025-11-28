from tool import valid_ip


class Computer:
    def __init__(self, ip, name=None, computer_type=None):
        self.ip = valid_ip(ip)
        self.name = name
        self.computer_type = computer_type
        self.pages = []

    def __str__(self):
        if self.computer_type and str(self.computer_type) == 'server':
            view = f"{self.ip}\n{self.name}"
            for page in self.pages:
                view += f"\n{page}"
            return view
        return f"PC: {str(self.name).capitalize()} IP: {self.ip}"

    def add_page(self, page):
        if str(self.computer_type) == 'server':
            self.pages.append(page)

    def count_pages(self):
        return len(self.pages)