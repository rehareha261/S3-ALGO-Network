import pytest
import networkx as nx
from network import Network
from unittest.mock import patch, mock_open

@pytest.fixture
def network():
    """Fixture to create a Network instance."""
    return Network()

def test_add_computer(network):
    """Test adding a computer to the network."""
    network.add_computer("Computer1")
    assert "Computer1" in network.computers.nodes, "Computer1 should be added to the network."

def test_add_link(network):
    """Test adding a link between two computers."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    assert network.computers.has_edge("Computer1", "Computer2"), "Link between Computer1 and Computer2 should exist."

def test_remove_link(network):
    """Test removing a link between two computers."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    network.remove_link("Computer1", "Computer2")
    assert not network.computers.has_edge("Computer1", "Computer2"), "Link between Computer1 and Computer2 should be removed."

def test_remove_nonexistent_link(network):
    """Test removing a link that does not exist."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    with pytest.raises(nx.NetworkXError):
        network.remove_link("Computer1", "Computer2")

def test_add_dns_entry(network):
    """Test adding a DNS entry."""
    network.add_dns_entry("example.com", "192.168.1.1")
    assert network.dns_cache["example.com"] == "192.168.1.1", "DNS entry for example.com should be 192.168.1.1."

def test_get_dns_entry(network):
    """Test retrieving a DNS entry."""
    network.add_dns_entry("example.com", "192.168.1.1")
    ip_address = network.get_dns_entry("example.com")
    assert ip_address == "192.168.1.1", "Retrieved IP address should be 192.168.1.1."

def test_get_nonexistent_dns_entry(network):
    """Test retrieving a DNS entry that does not exist."""
    ip_address = network.get_dns_entry("nonexistent.com")
    assert ip_address is None, "Nonexistent DNS entry should return None."

@patch("builtins.open", new_callable=mock_open)
def test_log_action(mock_open, network):
    """Test logging an action to a file."""
    network.add_computer("Computer1")
    mock_open.assert_called_once_with("network_log.txt", "a")
    handle = mock_open()
    handle.write.assert_called_with(f"{datetime.now()} - Added computer: Computer1\n")