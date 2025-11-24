import pytest
from unittest.mock import Mock, patch
from main import build_network
from computer import Computer
from network import Network
from page import Page
from tool import valid_ip

@pytest.fixture
def setup_network():
    """Fixture to set up a basic network for testing."""
    network = Network()
    c1 = Computer('10.168.292.133', 'South Africa', 'server')
    c2 = Computer('10.18.222.322', 'Reunion', 'server')
    c3 = Computer('10.25.678.55', 'Japan', 'server')
    network.add_computer(c1)
    network.add_computer(c2)
    network.add_computer(c3)
    network.add_link(c1, c2, time=10)
    network.add_link(c1, c3, time=20)
    network.add_link(c2, c3, time=30)
    return network, c1, c2, c3

def test_computer_initialization():
    """Test the initialization of a Computer object."""
    computer = Computer('192.168.1.1', 'USA', 'server')
    assert computer.ip == '192.168.1.1'
    assert computer.location == 'USA'
    assert computer.type == 'server'
    assert computer.page == []

def test_page_initialization():
    """Test the initialization of a Page object."""
    page = Page("example.com")
    assert page.url == "example.com"

def test_network_initialization():
    """Test the initialization of a Network object."""
    network = Network()
    assert network.computers == []
    assert network.links == {}

def test_add_computer(setup_network):
    """Test adding a computer to the network."""
    network, c1, _, _ = setup_network
    c4 = Computer('192.168.1.4', 'Germany', 'client')
    network.add_computer(c4)
    assert c4 in network.computers

def test_add_link(setup_network):
    """Test adding a link between computers in the network."""
    network, c1, c2, _ = setup_network
    network.add_link(c1, c2, time=15)
    assert network.links[(c1, c2)] == 15

def test_get_network_statistics(setup_network):
    """Test retrieving network statistics."""
    network, _, _, _ = setup_network
    stats = network.get_network_statistics()
    assert stats['total_servers'] == 3
    assert stats['total_connections'] == 3
    assert 'most_connected_server' in stats
    assert 'average_travel_time' in stats

def test_invalid_ip():
    """Test the valid_ip function with invalid IP addresses."""
    assert not valid_ip('999.999.999.999')
    assert not valid_ip('abc.def.ghi.jkl')

def test_valid_ip():
    """Test the valid_ip function with valid IP addresses."""
    assert valid_ip('192.168.1.1')
    assert valid_ip('10.0.0.1')

def test_build_network():
    """Test the build_network function."""
    with patch('main.Network') as MockNetwork:
        mock_network = MockNetwork.return_value
        build_network()
        assert mock_network.add_computer.call_count == 3
        assert mock_network.add_link.call_count == 3
        assert mock_network.get_network_statistics.called

def test_network_modification_logging():
    """Test that network modifications are logged."""
    with patch('builtins.open', new_callable=Mock) as mock_open:
        network = Network()
        c1 = Computer('10.168.292.133', 'South Africa', 'server')
        network.add_computer(c1)
        mock_open.assert_called_once_with('network_log.txt', 'a')
        handle = mock_open()
        handle.write.assert_called_with('Added computer: 10.168.292.133\n')