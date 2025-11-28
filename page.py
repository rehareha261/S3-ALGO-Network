from datetime import datetime

class Page:
    def __init__(self, domain, size, category, language):
        self.domain = domain
        self.content = f"<h1>Welcome on {domain}</h1>"
        self.creation_date = datetime.now()
        self.size = size
        self.category = category
        self.language = language

    def __str__(self):
        return f"Domain: {self.domain}\nCreation Date: {self.creation_date}\nSize: {self.size} bytes\nCategory: {self.category}\nLanguage: {self.language}"

    def get_metadata(self):
        return {
            'domain': self.domain,
            'creation_date': self.creation_date,
            'size': self.size,
            'category': self.category,
            'language': self.language
        }