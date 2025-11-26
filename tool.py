import csv
from computer import Computer

def import_servers_from_csv(csv_file_path):
    servers = []
    try:
        with open(csv_file_path, 'r') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                ip = row.get('ip')
                name = row.get('name')
                computer_type = row.get('type', 'server')
                server = Computer(ip, name, computer_type)
                servers.append(server)
        return servers
    except Exception as e:
        print(f"Error reading CSV file: {e}")
        return []