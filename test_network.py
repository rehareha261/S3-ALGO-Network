import pytest
from unittest.mock import patch, mock_open
from network import Network
from computer import Computer

@pytest.fixture
def network():
    return Network()

def test_add_computer(network):
    computer1 = Computer(ip="192.168.1.1")
    computer2 = Computer(ip="192.168.1.2")
    
    network.add_computer(computer1)
    network.add_computer(computer2)
    
    assert computer1 in network.computers, "Computer1 should be in the network"
    assert computer2 in network.computers, "Computer2 should be in the network"
    assert len(network.computers) == 2, "There should be exactly 2 computers in the network"

def test_add_computer_duplicate(network):
    computer = Computer(ip="192.168.1.1")
    
    network.add_computer(computer)
    network.add_computer(computer)  # Adding the same computer again
    
    assert len(network.computers) == 1, "Duplicate computers should not be added to the network"

def test_connect(network):
    with patch('builtins.open', mock_open()) as mocked_file:
        network.connect("192.168.1.1", "192.168.1.2", 50)
        
        assert network.is_connected("192.168.1.1", "192.168.1.2"), "Computers should be connected"
        mocked_file.assert_called_once_with("network_changes.log", "a")

def test_connect_existing_connection(network):
    network.connect("192.168.1.1", "192.168.1.2", 50)
    network.connect("192.168.1.1", "192.168.1.2", 50)  # Trying to connect again
    
    assert len(network.connections) == 1, "Duplicate connections should not be added"

def test_is_connected(network):
    network.connect("192.168.1.1", "192.168.1.2", 50)
    
    assert network.is_connected("192.168.1.1", "192.168.1.2"), "Computers should be connected"
    assert not network.is_connected("192.168.1.2", "192.168.1.3"), "Computers should not be connected"

def test_disconnect(network):
    with patch('builtins.open', mock_open()) as mocked_file:
        network.connect("192.168.1.1", "192.168.1.2", 50)
        network.disconnect("192.168.1.1", "192.168.1.2")
        
        assert not network.is_connected("192.168.1.1", "192.168.1.2"), "Computers should be disconnected"
        mocked_file.assert_called_with("network_changes.log", "a")

def test_disconnect_nonexistent_connection(network):
    with patch('builtins.open', mock_open()) as mocked_file:
        network.disconnect("192.168.1.1", "192.168.1.2")  # Disconnecting non-existent connection
        
        assert not network.is_connected("192.168.1.1", "192.168.1.2"), "Computers should not be connected"

def test_slow_connection_notification(network):
    with patch('builtins.print') as mocked_print:
        network.connect("192.168.1.1", "192.168.1.2", 200)  # Slow connection
        
        mocked_print.assert_called_once_with("Slow connection detected between 192.168.1.1 and 192.168.1.2: 200ms (color: red)")

def test_slow_connection_threshold(network):
    with patch('builtins.print') as mocked_print:
        network.connect("192.168.1.1", "192.168.1.2", 120)  # Slightly slow connection
        
        mocked_print.assert_called_once_with("Slow connection detected between 192.168.1.1 and 192.168.1.2: 120ms (color: orange)")