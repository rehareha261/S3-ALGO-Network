import socket
from computer import Computer

class Network:
    def __init__(self):
        self.computers = []

    def add_computer(self, computer):
        if isinstance(computer, Computer):
            self.computers.append(computer)

    def find_computer_by_ip(self, ip):
        for computer in self.computers:
            if computer.ip == ip:
                return computer
        return None

    def test_connectivity(self, ip1, ip2, timeout=5):
        """
        Test whether two servers can communicate.

        :param ip1: IP address of the first server
        :param ip2: IP address of the second server
        :param timeout: Timeout for the connection in seconds
        :return: Tuple (status, message)
        """
        server1 = self.find_computer_by_ip(ip1)
        server2 = self.find_computer_by_ip(ip2)
        
        if server1 is None or server2 is None:
            return False, "One or both servers not found in the network."

        try:
            # Simulate the connection test with a socket
            socket.create_connection((server1.ip, 80), timeout=timeout)
            socket.create_connection((server2.ip, 80), timeout=timeout)
            return True, f"Servers {ip1} and {ip2} are reachable and connected successfully."
        except (socket.timeout, socket.error) as e:
            return False, f"Connection failed between {ip1} and {ip2}: {e}"