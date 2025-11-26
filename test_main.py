import pytest
from unittest.mock import patch, MagicMock
from main import build_network_from_csv, build_network
from computer import Computer
from network import Network
from page import Page
from tool import import_servers_from_csv

# Mock data for testing
mock_csv_data = [
    {"ip": "192.168.1.1", "location": "USA", "type": "server"},
    {"ip": "192.168.1.2", "location": "Canada", "type": "server"}
]

@pytest.fixture
def mock_import_servers_from_csv():
    with patch('tool.import_servers_from_csv', return_value=mock_csv_data) as mock:
        yield mock

@pytest.fixture
def sample_network():
    network = Network()
    c1 = Computer('10.168.292.133', 'South Africa', 'server')
    c2 = Computer('10.18.222.322', 'Reunion', 'server')
    network.add_computer(c1)
    network.add_computer(c2)
    return network

def test_build_network_from_csv(mock_import_servers_from_csv):
    """Test building a network from a CSV file."""
    network = build_network_from_csv("fake_path.csv")
    assert isinstance(network, Network), "The result should be a Network instance"
    assert len(network.computers) == 2, "Network should have 2 computers"
    assert network.computers[0].ip == "192.168.1.1", "First computer IP should match CSV data"
    assert network.computers[1].location == "Canada", "Second computer location should match CSV data"

def test_build_network():
    """Test building a network with predefined computers and pages."""
    network = build_network()
    assert isinstance(network, Network), "The result should be a Network instance"
    assert len(network.computers) == 2, "Network should have 2 computers"
    assert network.computers[0].ip == '10.168.292.133', "First computer IP should be '10.168.292.133'"
    assert len(network.computers[0].page) == 3, "First computer should have 3 pages"
    assert network.computers[1].location == 'Reunion', "Second computer location should be 'Reunion'"

def test_computer_initialization():
    """Test initializing a Computer instance."""
    computer = Computer('192.168.0.1', 'USA', 'server')
    assert computer.ip == '192.168.0.1', "IP should be '192.168.0.1'"
    assert computer.location == 'USA', "Location should be 'USA'"
    assert computer.type == 'server', "Type should be 'server'"

def test_network_add_computer(sample_network):
    """Test adding a computer to the network."""
    new_computer = Computer('192.168.0.3', 'UK', 'client')
    sample_network.add_computer(new_computer)
    assert len(sample_network.computers) == 3, "Network should have 3 computers after adding one"
    assert sample_network.computers[-1].ip == '192.168.0.3', "Last added computer IP should be '192.168.0.3'"

def test_page_initialization():
    """Test initializing a Page instance."""
    page = Page("example.com")
    assert page.url == "example.com", "Page URL should be 'example.com'"

def test_invalid_ip_raises_error():
    """Test that an invalid IP raises an error."""
    with pytest.raises(ValueError, match="Invalid IP address"):
        Computer('999.999.999.999', 'Nowhere', 'server')

def test_import_servers_from_csv_called(mock_import_servers_from_csv):
    """Test that import_servers_from_csv is called with correct arguments."""
    build_network_from_csv("test_path.csv")
    mock_import_servers_from_csv.assert_called_once_with("test_path.csv")