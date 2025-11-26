import unittest
from controllers.import_controller import ImportController
from network import Network


class TestImportController(unittest.TestCase):
    def setUp(self):
        self.import_controller = ImportController("test_data/servers.csv")

    def test_import_servers(self):
        network = self.import_controller.import_servers()
        self.assertIsInstance(network, Network)
        self.assertGreater(len(network.computers.nodes), 0)

        # Add further assertions to check specific server and connections
        # This requires a sample CSV file with expected known data

if __name__ == '__main__':
    unittest.main()