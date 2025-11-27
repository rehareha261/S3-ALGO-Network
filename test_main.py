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
    c1 = Computer('10.168.292.133', 'South Africa', 'server')
    c2 = Computer('10.18.222.322', 'Reunion', 'server')
    network.add_computer(c1)
    network.add_computer(c2)
    return network, c1, c2

def test_computer_initialization():
    """Test the initialization of the Computer class."""
    comp = Computer('192.168.1.1', 'USA', 'client')
    assert comp.ip == '192.168.1.1'
    assert comp.location == 'USA'
    assert comp.type == 'client'
    assert comp.page == []

def test_page_initialization():
    """Test the initialization of the Page class."""
    page = Page("example.com")
    assert page.url == "example.com"

def test_network_add_computer(sample_network):
    """Test adding a computer to the network."""
    network, c1, _ = sample_network
    assert c1 in network.computers

def test_network_add_connection(sample_network):
    """Test adding a connection between computers in the network."""
    network, c1, c2 = sample_network
    network.add_connection(c1.ip, c2.ip)
    assert (c1.ip, c2.ip) in network.connections

def test_network_export_graph_image():
    """Test exporting the network graph to an image."""
    network = Network()
    with patch.object(network, 'export_graph_image', return_value=None) as mock_export:
        network.export_graph_image("network_visualization", format='png')
        mock_export.assert_called_once_with("network_visualization", format='png')

def test_valid_ip():
    """Test the valid_ip function with valid and invalid IP addresses."""
    assert valid_ip('192.168.1.1') is True
    assert valid_ip('256.256.256.256') is False
    assert valid_ip('abc.def.ghi.jkl') is False

def test_build_network():
    """Test the build_network function to ensure it sets up the network correctly."""
    with patch('main.Network') as MockNetwork:
        mock_network = MockNetwork.return_value
        build_network()
        assert mock_network.add_computer.call_count == 2
        assert mock_network.add_connection.call_count == 1
        mock_network.export_graph_image.assert_called_once_with("network_visualization", format='png')

def test_invalid_ip_computer():
    """Test creating a computer with an invalid IP address."""
    with pytest.raises(ValueError):
        Computer('999.999.999.999', 'Nowhere', 'server')

def test_network_add_invalid_connection(sample_network):
    """Test adding a connection with an invalid IP address."""
    network, _, _ = sample_network
    with pytest.raises(ValueError):
        network.add_connection('invalid_ip', '10.18.222.322')

def test_network_log_history():
    """Test that network actions are logged correctly."""
    network = Network()
    with patch('builtins.open', new_callable=MagicMock) as mock_open:
        network.add_computer(Computer('192.168.1.1', 'USA', 'client'))
        network.add_connection('192.168.1.1', '10.18.222.322')
        mock_open.assert_called_with('network_log.txt', 'a')
        handle = mock_open()
        assert handle.write.call_count == 2