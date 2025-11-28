import pytest
from unittest.mock import MagicMock, mock_open, patch
from computer import Computer
from network import Network

@pytest.fixture
def network():
    return Network()

@pytest.fixture
def server1():
    return Computer("192.0.2.1", "Server1", "server")

@pytest.fixture
def server2():
    return Computer("192.0.2.2", "Server2", "server")

def test_dns_entry_addition(network):
    """Test adding a DNS entry to the network."""
    network.add_dns_entry("example.com", "192.0.2.1")
    assert network.get_dns_entry("example.com") == "192.0.2.1"

def test_dns_entry_addition_nonexistent(network):
    """Test retrieving a non-existent DNS entry."""
    assert network.get_dns_entry("nonexistent.com") is None

def test_dns_distribution(server1, server2):
    """Test DNS entry distribution between servers."""
    server1.add_dns_entry("example.com", "192.0.2.3")
    server1.sync_dns_with_peer(server2)
    assert server2.get_dns_entry("example.com") == "192.0.2.3"

def test_dns_distribution_no_entry(server1, server2):
    """Test DNS distribution when no entry exists."""
    server1.sync_dns_with_peer(server2)
    assert server2.get_dns_entry("example.com") is None

def test_log_action():
    """Test logging of network actions."""
    with patch("builtins.open", mock_open(read_data="Added computer: 192.0.2.1")) as mock_file:
        network = Network()
        network.add_computer("192.0.2.1")
        mock_file.assert_called_with("network_log.txt", "r")
        logs = mock_file().read()
        assert "Added computer: 192.0.2.1" in logs

def test_add_computer(network):
    """Test adding a computer to the network."""
    network.add_computer("192.0.2.1")
    # Assuming there's a method to list computers, which should be tested
    assert "192.0.2.1" in network.list_computers()

def test_add_computer_duplicate(network):
    """Test adding a duplicate computer to the network."""
    network.add_computer("192.0.2.1")
    with pytest.raises(ValueError, match="Computer already exists"):
        network.add_computer("192.0.2.1")

def test_sync_dns_with_peer_invalid(server1):
    """Test syncing DNS with an invalid peer."""
    with pytest.raises(TypeError, match="Invalid peer type"):
        server1.sync_dns_with_peer(None)

def test_add_dns_entry_invalid_ip(network):
    """Test adding a DNS entry with an invalid IP address."""
    with pytest.raises(ValueError, match="Invalid IP address format"):
        network.add_dns_entry("example.com", "invalid_ip")