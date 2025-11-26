import pandas as pd
from computer import Computer
from network import Network


class ImportController:
    def __init__(self, file_path):
        self.file_path = file_path

    def import_servers(self):
        data = pd.read_csv(self.file_path)
        network = Network()

        for _, row in data.iterrows():
            server = Computer(ip=row['ip'], name=row['name'], computer_type=row['type'])
            # Assuming there are more columns for connected servers
            connections = row['connections'].split(';') if 'connections' in row else []
            for connection in connections:
                connection_ip, time = connection.split(',')
                connection_server = self._find_or_create_server(network, connection_ip)
                network.add_computer(connection_server)
                network.add_link(server, connection_server, time=float(time))
        
            network.add_computer(server)
        return network

    def _find_or_create_server(self, network, ip):
        for computer in network.computers.nodes:
            if computer.ip == ip:
                return computer
        return Computer(ip=ip)