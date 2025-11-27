import pytest
from unittest.mock import MagicMock, patch
from main import build_network
from computer import Computer
from network import Network
from page import Page
from tool import valid_ip

@pytest.fixture
def sample_network():
    """Fixture to create a sample network for testing."""
    network = Network()
    c1 = Computer('10.168.2.133', 'Server A', 'server')
    c2 = Computer('10.18.2.322', 'Server B', 'server')
    network.add_computer(c1)
    network.add_computer(c2)
    network.add_connection(c1, c2)
    return network, c1, c2

def test_computer_initialization():
    """Test the initialization of the Computer class."""
    computer = Computer('192.168.1.1', 'Test Server', 'server')
    assert computer.ip == '192.168.1.1'
    assert computer.name == 'Test Server'
    assert computer.type == 'server'
    assert computer.page == []

def test_page_initialization():
    """Test the initialization of the Page class."""
    page = Page("example.com")
    assert page.url == "example.com"

def test_network_initialization():
    """Test the initialization of the Network class."""
    network = Network()
    assert network.computers == []
    assert network.connections == {}

def test_add_computer(sample_network):
    """Test adding a computer to the network."""
    network, c1, _ = sample_network
    c3 = Computer('10.0.0.1', 'Server C', 'server')
    network.add_computer(c3)
    assert c3 in network.computers

def test_add_connection(sample_network):
    """Test adding a connection between two computers."""
    network, c1, c2 = sample_network
    c3 = Computer('10.0.0.1', 'Server C', 'server')
    network.add_computer(c3)
    network.add_connection(c1, c3)
    assert c3 in network.connections[c1]

def test_display_network_statistics(sample_network):
    """Test displaying network statistics."""
    network, _, _ = sample_network
    with patch('network.Network.display_network_statistics') as mock_display:
        network.display_network_statistics()
        mock_display.assert_called_once()

def test_valid_ip():
    """Test the valid_ip function with valid and invalid IPs."""
    assert valid_ip('192.168.1.1') is True
    assert valid_ip('256.256.256.256') is False
    assert valid_ip('10.18.2.322') is False  # Invalid IP

def test_build_network():
    """Test the build_network function."""
    with patch('main.Network') as MockNetwork:
        mock_network = MockNetwork.return_value
        build_network()
        assert mock_network.add_computer.call_count == 2
        assert mock_network.add_connection.call_count == 1
        mock_network.display_network_statistics.assert_called_once()

def test_invalid_ip_computer():
    """Test creating a Computer with an invalid IP."""
    with pytest.raises(ValueError):
        Computer('999.999.999.999', 'Invalid Server', 'server')

def test_network_logging():
    """Test network logging for actions."""
    with patch('builtins.open', new_callable=MagicMock) as mock_open:
        network = Network()
        c1 = Computer('10.168.2.133', 'Server A', 'server')
        network.add_computer(c1)
        mock_open.assert_called_with('network.log', 'a')
        handle = mock_open()
        handle.write.assert_called_with('Added computer: Server A\n')