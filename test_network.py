import pytest
import networkx as nx
from network import Network

@pytest.fixture
def network():
    """Fixture to create a new Network instance for each test."""
    return Network()

def test_add_computer(network):
    """Test adding a computer to the network."""
    network.add_computer('Computer1')
    assert 'Computer1' in network.computers.nodes, "Computer1 should be added to the network nodes"

def test_add_link(network):
    """Test adding a link between two computers."""
    network.add_computer('Computer1')
    network.add_computer('Computer2')
    network.add_link('Computer1', 'Computer2', time=5)
    assert ('Computer1', 'Computer2') in network.computers.edges, "Link should be added between Computer1 and Computer2"

def test_remove_link(network):
    """Test removing a link between two computers."""
    network.add_computer('Computer1')
    network.add_computer('Computer2')
    network.add_link('Computer1', 'Computer2', time=5)
    network.remove_link('Computer1', 'Computer2')
    assert ('Computer1', 'Computer2') not in network.computers.edges, "Link should be removed between Computer1 and Computer2"

def test_remove_link_nonexistent(network):
    """Test removing a link that doesn't exist."""
    network.add_computer('Computer1')
    network.add_computer('Computer2')
    with pytest.raises(nx.NetworkXError):
        network.remove_link('Computer1', 'Computer2')

def test_remove_computer(network):
    """Test removing a computer from the network."""
    network.add_computer('Computer1')
    network.remove_computer('Computer1')
    assert 'Computer1' not in network.computers.nodes, "Computer1 should be removed from the network nodes"

def test_remove_computer_nonexistent(network):
    """Test removing a computer that doesn't exist."""
    with pytest.raises(nx.NetworkXError):
        network.remove_computer('NonExistentComputer')

def test_get_network_statistics(network):
    """Test retrieving network statistics."""
    network.add_computer('Computer1')
    network.add_computer('Computer2')
    network.add_link('Computer1', 'Computer2', time=5)
    stats = network.get_network_statistics()
    assert stats['Total Servers'] == 2, "There should be 2 servers in the network"
    assert stats['Total Connections'] == 1, "There should be 1 connection in the network"
    assert stats['Most Connected Server'] in ['Computer1', 'Computer2'], "Most connected server should be either Computer1 or Computer2"
    assert stats['Average Travel Time'] == 5, "Average travel time should be 5"

def test_logging_actions(network, mocker):
    """Test that actions are logged correctly."""
    mock_logger = mocker.patch.object(network, 'log_action')
    network.add_computer('Computer1')
    network.add_link('Computer1', 'Computer2', time=5)
    network.remove_link('Computer1', 'Computer2')
    network.remove_computer('Computer1')
    assert mock_logger.call_count == 4, "There should be 4 log actions recorded"