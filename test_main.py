import pytest
from unittest.mock import MagicMock
from main import main
from network import Network
from computer import Computer

@pytest.fixture
def setup_network():
    """Fixture to set up a network with two servers."""
    network = Network()
    server1 = Computer(ip="192.168.1.1", name="Server1", computer_type="server")
    server2 = Computer(ip="192.168.1.2", name="Server2", computer_type="server")
    network.add_computer(server1)
    network.add_computer(server2)
    network.add_link(server1, server2, time=10)
    return network, server1, server2

def test_add_computer(setup_network):
    """Test adding a computer to the network."""
    network, server1, server2 = setup_network
    assert server1 in network.computers, "Server1 should be in the network"
    assert server2 in network.computers, "Server2 should be in the network"

def test_remove_computer(setup_network):
    """Test removing a computer from the network."""
    network, server1, server2 = setup_network
    network.remove_computer(server1)
    assert server1 not in network.computers, "Server1 should be removed from the network"
    assert server2 in network.computers, "Server2 should still be in the network"

def test_add_link(setup_network):
    """Test adding a link between computers."""
    network, server1, server2 = setup_network
    assert (server1, server2) in network.links, "Link between Server1 and Server2 should exist"

def test_remove_link_on_computer_removal(setup_network):
    """Test that removing a computer also removes its links."""
    network, server1, server2 = setup_network
    network.remove_computer(server1)
    assert (server1, server2) not in network.links, "Link between Server1 and Server2 should be removed"

def test_main_function(monkeypatch):
    """Test the main function."""
    mock_network = MagicMock(spec=Network)
    mock_computer = MagicMock(spec=Computer)
    monkeypatch.setattr('main.Network', lambda: mock_network)
    monkeypatch.setattr('main.Computer', lambda ip, name, computer_type: mock_computer)
    
    main()
    
    # Check that computers were added
    assert mock_network.add_computer.call_count == 2, "Two computers should be added"
    # Check that a link was added
    mock_network.add_link.assert_called_once_with(mock_computer, mock_computer, time=10)
    # Check that a computer was removed
    mock_network.remove_computer.assert_called_once_with(mock_computer)

def test_invalid_computer_removal(setup_network):
    """Test removing a computer that does not exist in the network."""
    network, server1, server2 = setup_network
    non_existent_computer = Computer(ip="192.168.1.3", name="Server3", computer_type="server")
    with pytest.raises(ValueError, match="Computer not found in network"):
        network.remove_computer(non_existent_computer)