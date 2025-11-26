import pytest
from unittest.mock import patch, mock_open, MagicMock
from tool import import_servers_from_csv
from computer import Computer

# Mock class Computer for testing purposes
class MockComputer:
    def __init__(self, ip, name, computer_type):
        self.ip = ip
        self.name = name
        self.computer_type = computer_type

    def __eq__(self, other):
        return (self.ip == other.ip and
                self.name == other.name and
                self.computer_type == other.computer_type)

@pytest.fixture
def mock_computer_class():
    with patch('tool.Computer', MockComputer):
        yield

def test_import_servers_from_csv_valid_data(mock_computer_class):
    csv_content = "ip,name,type\n192.168.1.1,Server1,server\n192.168.1.2,Server2,server\n"
    with patch('builtins.open', mock_open(read_data=csv_content)):
        servers = import_servers_from_csv('dummy_path.csv')
        assert len(servers) == 2
        assert servers[0] == MockComputer('192.168.1.1', 'Server1', 'server')
        assert servers[1] == MockComputer('192.168.1.2', 'Server2', 'server')

def test_import_servers_from_csv_missing_type(mock_computer_class):
    csv_content = "ip,name\n192.168.1.1,Server1\n"
    with patch('builtins.open', mock_open(read_data=csv_content)):
        servers = import_servers_from_csv('dummy_path.csv')
        assert len(servers) == 1
        assert servers[0] == MockComputer('192.168.1.1', 'Server1', 'server')

def test_import_servers_from_csv_empty_file(mock_computer_class):
    csv_content = ""
    with patch('builtins.open', mock_open(read_data=csv_content)):
        servers = import_servers_from_csv('dummy_path.csv')
        assert len(servers) == 0

def test_import_servers_from_csv_invalid_file_path(mock_computer_class):
    with patch('builtins.open', side_effect=FileNotFoundError):
        servers = import_servers_from_csv('invalid_path.csv')
        assert len(servers) == 0

def test_import_servers_from_csv_invalid_csv_format(mock_computer_class):
    csv_content = "ip,name,type\n192.168.1.1,Server1\n192.168.1.2,Server2,server,extra_column\n"
    with patch('builtins.open', mock_open(read_data=csv_content)):
        servers = import_servers_from_csv('dummy_path.csv')
        assert len(servers) == 1
        assert servers[0] == MockComputer('192.168.1.1', 'Server1', 'server')