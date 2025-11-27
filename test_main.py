import pytest
from unittest.mock import MagicMock
from main import build_network
from computer import Computer
from network import Network
from page import Page
from tool import valid_ip

@pytest.fixture
def setup_network():
    """Fixture to set up a basic network for testing."""
    return build_network()

def test_computer_initialization():
    """Test the initialization of the Computer class."""
    computer = Computer('192.168.1.1', 'USA', 'client')
    assert computer.ip == '192.168.1.1', "IP address should be initialized correctly."
    assert computer.location == 'USA', "Location should be initialized correctly."
    assert computer.type == 'client', "Type should be initialized correctly."

def test_page_initialization():
    """Test the initialization of the Page class."""
    page = Page("example.com")
    assert page.url == "example.com", "URL should be initialized correctly."

def test_network_initialization():
    """Test the initialization of the Network class."""
    network = Network()
    assert isinstance(network, Network), "Network should be initialized correctly."

def test_build_network(setup_network):
    """Test the build_network function."""
    network = setup_network
    assert len(network.computers) == 2, "Network should have 2 computers initialized."
    assert len(network.links) == 1, "Network should have 1 link initialized."

def test_add_computer():
    """Test adding a computer to the network."""
    network = Network()
    computer = Computer('192.168.1.2', 'France', 'server')
    network.add_computer(computer)
    assert computer in network.computers, "Computer should be added to the network."

def test_add_link():
    """Test adding a link between two computers."""
    network = Network()
    c1 = Computer('192.168.1.3', 'Germany', 'server')
    c2 = Computer('192.168.1.4', 'Italy', 'server')
    network.add_computer(c1)
    network.add_computer(c2)
    network.add_link(c1, c2, 50)
    assert (c1, c2) in network.links, "Link should be added between computers."

def test_simulate_latency():
    """Test the simulate_latency function."""
    network = Network()
    latency = network.simulate_latency(0.5, 1000)
    assert latency > 0, "Latency should be a positive value."

def test_measure_latency():
    """Test the measure_latency function."""
    network = Network()
    c1 = Computer('192.168.1.5', 'Spain', 'server')
    c2 = Computer('192.168.1.6', 'Portugal', 'server')
    network.add_computer(c1)
    network.add_computer(c2)
    network.add_link(c1, c2, 100)
    latency = network.measure_latency(c1, c2)
    assert latency == 100, "Measured latency should match the link latency."

def test_valid_ip():
    """Test the valid_ip function."""
    assert valid_ip('192.168.1.1') is True, "Should return True for a valid IP."
    assert valid_ip('999.999.999.999') is False, "Should return False for an invalid IP."

def test_invalid_computer_ip():
    """Test adding a computer with an invalid IP."""
    with pytest.raises(ValueError):
        Computer('999.999.999.999', 'Nowhere', 'server')

def test_network_logging():
    """Test that network actions are logged."""
    network = Network()
    network.logger = MagicMock()
    c1 = Computer('192.168.1.7', 'UK', 'server')
    network.add_computer(c1)
    network.logger.info.assert_called_with("Added computer: 192.168.1.7")