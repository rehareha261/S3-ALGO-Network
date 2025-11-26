import csv

class Network:
    # ... code existant ...

    def import_from_csv(self, csv_file_path):
        try:
            with open(csv_file_path, newline='') as csvfile:
                reader = csv.reader(csvfile)
                for row in reader:
                    # Assuming CSV format is: computer_ip, connected_computers
                    computer_ip = row[0]
                    connected_computers = row[1:]
                    computer = self._find_or_create_computer(computer_ip)
                    for connected_ip in connected_computers:
                        connected_computer = self._find_or_create_computer(connected_ip)
                        self.connect(computer, connected_computer)
            logging.info(f"Importation des serveurs et connexions depuis {csv_file_path} réussie.")
        except Exception as e:
            logging.error(f"Erreur lors de l'importation depuis {csv_file_path}: {e}")

    def _find_or_create_computer(self, ip):
        computer = next((c for c in self.computers if c.ip == ip), None)
        if not computer:
            computer = Computer(ip)
            self.add_computer(computer)
        return computer