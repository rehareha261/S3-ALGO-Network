import unittest
from computer import Computer
from network import Network

class TestDnsCache(unittest.TestCase):

    def test_dns_entry_addition(self):
        network = Network()
        network.add_dns_entry("example.com", "192.0.2.1")
        self.assertEqual(network.get_dns_entry("example.com"), "192.0.2.1")

    def test_dns_distribution(self):
        server1 = Computer("192.0.2.1", "Server1", "server")
        server2 = Computer("192.0.2.2", "Server2", "server")
        server1.add_dns_entry("example.com", "192.0.2.3")
        server1.sync_dns_with_peer(server2)
        self.assertEqual(server2.get_dns_entry("example.com"), "192.0.2.3")

    def test_log_action(self):
        network = Network()
        network.add_computer("192.0.2.1")
        with open("network_log.txt", "r") as log_file:
            logs = log_file.read()
        self.assertIn("Added computer: 192.0.2.1", logs)

if __name__ == '__main__':
    unittest.main()