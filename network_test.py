import unittest
from network import Network
from computer import Computer

class TestNetwork(unittest.TestCase):

    def setUp(self):
        self.network = Network()
        self.server1 = Computer('192.168.1.1', 'Server 1', 'server')
        self.server2 = Computer('192.168.1.2', 'Server 2', 'server')

        self.network.add_computer(self.server1)
        self.network.add_computer(self.server2)

    def test_connectivity_success(self):
        status, message = self.network.test_connectivity('192.168.1.1', '192.168.1.2')
        self.assertTrue(status)
        self.assertIn("connected successfully", message)

    def test_connectivity_failure(self):
        status, message = self.network.test_connectivity('192.168.1.1', '10.0.0.1')
        self.assertFalse(status)
        self.assertIn("not found", message)

if __name__ == "__main__":
    unittest.main()