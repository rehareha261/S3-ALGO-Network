import pytest
from unittest.mock import MagicMock, patch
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
    network.add_computer(c1)
    network.add_computer(c2)
    return network, c1, c2

def test_build_network():
    """Test the build_network function to ensure it creates the correct network setup."""
    with patch('main.Network') as MockNetwork:
        mock_network = MockNetwork.return_value
        build_network()
        assert mock_network.add_computer.call_count == 2, "Should add two computers to the network"
        assert mock_network.connect.call_count == 2, "Should establish two connections between computers"

def test_computer_initialization():
    """Test the initialization of the Computer class."""
    computer = Computer('192.168.0.1', 'USA', 'client')
    assert computer.ip == '192.168.0.1', "IP should be initialized correctly"
    assert computer.location == 'USA', "Location should be initialized correctly"
    assert computer.type == 'client', "Type should be initialized correctly"
    assert computer.page == [], "Page list should be initialized as empty"

def test_page_initialization():
    """Test the initialization of the Page class."""
    page = Page("example.com")
    assert page.url == "example.com", "URL should be initialized correctly"

def test_network_add_computer(setup_network):
    """Test adding a computer to the network."""
    network, c1, _ = setup_network
    c3 = Computer('192.168.1.1', 'France', 'client')
    network.add_computer(c3)
    assert c3 in network.computers, "Computer should be added to the network"

def test_network_connect(setup_network):
    """Test connecting two computers in the network."""
    network, c1, c2 = setup_network
    network.connect(c1.ip, c2.ip, 100)
    assert (c1.ip, c2.ip) in network.connections, "Connection should be established between computers"
    assert network.connections[(c1.ip, c2.ip)] == 100, "Latency should be set correctly"

def test_network_connect_invalid_ip(setup_network):
    """Test connecting computers with invalid IP addresses."""
    network, c1, c2 = setup_network
    with pytest.raises(ValueError):
        network.connect('invalid_ip', c2.ip, 100)

def test_valid_ip():
    """Test the valid_ip function with valid and invalid IPs."""
    assert valid_ip('192.168.1.1'), "Should return True for a valid IP"
    assert not valid_ip('999.999.999.999'), "Should return False for an invalid IP"
    assert not valid_ip('invalid_ip'), "Should return False for a non-numeric IP"

def test_slow_connection_notification(setup_network):
    """Test that slow connections are notified correctly."""
    network, c1, c2 = setup_network
    with patch('main.Network.notify_slow_connection') as mock_notify:
        network.connect(c1.ip, c2.ip, 150)  # Assuming 150ms is considered slow
        mock_notify.assert_called_once_with(c1.ip, c2.ip, 150), "Should notify for slow connection"

def test_network_logging():
    """Test that network actions are logged correctly."""
    with patch('main.open', new_callable=MagicMock) as mock_open:
        network = Network()
        c1 = Computer('192.168.0.1', 'USA', 'client')
        network.add_computer(c1)
        mock_open.assert_called_once_with('network_log.txt', 'a')
        handle = mock_open()
        handle.write.assert_called_with('Added computer: 192.168.0.1\n')