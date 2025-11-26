import pytest
import os
import logging
from network import Network

@pytest.fixture
def network():
    """Fixture to create a Network instance for testing."""
    return Network()

def test_setup_logging(network):
    """Test that logging is set up correctly."""
    log_file = 'network_log.txt'
    assert os.path.exists(log_file), "Log file should exist after setup_logging is called."

def test_add_computer(network):
    """Test adding a computer to the network."""
    network.add_computer("Computer1")
    assert "Computer1" in network.computers, "Computer1 should be added to the network."

def test_remove_computer(network):
    """Test removing a computer from the network."""
    network.add_computer("Computer1")
    network.remove_computer("Computer1")
    assert "Computer1" not in network.computers, "Computer1 should be removed from the network."

def test_remove_nonexistent_computer(network):
    """Test removing a computer that does not exist in the network."""
    network.remove_computer("Computer1")
    assert "Computer1" not in network.computers, "Removing a non-existent computer should not affect the network."

def test_connect_computers(network):
    """Test connecting two computers in the network."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.connect("Computer1", "Computer2")
    assert "Computer2" in network.connections["Computer1"], "Computer1 should be connected to Computer2."

def test_connect_nonexistent_computers(network):
    """Test connecting computers that do not exist in the network."""
    network.connect("Computer1", "Computer2")
    assert "Computer1" not in network.connections, "Non-existent computers should not be connected."

def test_disconnect_computers(network):
    """Test disconnecting two connected computers in the network."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.connect("Computer1", "Computer2")
    network.disconnect("Computer1", "Computer2")
    assert "Computer2" not in network.connections["Computer1"], "Computer1 should be disconnected from Computer2."

def test_disconnect_nonexistent_connection(network):
    """Test disconnecting computers that are not connected."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.disconnect("Computer1", "Computer2")
    assert "Computer1" not in network.connections or "Computer2" not in network.connections["Computer1"], "Non-existent connection should not affect the network."

def test_logging_actions(network, caplog):
    """Test that actions are logged correctly."""
    with caplog.at_level(logging.INFO):
        network.add_computer("Computer1")
        network.remove_computer("Computer1")
        network.add_computer("Computer2")
        network.add_computer("Computer3")
        network.connect("Computer2", "Computer3")
        network.disconnect("Computer2", "Computer3")
    
    assert "Added computer: Computer1" in caplog.text, "Adding Computer1 should be logged."
    assert "Removed computer: Computer1" in caplog.text, "Removing Computer1 should be logged."
    assert "Connected Computer2 to Computer3" in caplog.text, "Connecting Computer2 to Computer3 should be logged."
    assert "Disconnected Computer2 from Computer3" in caplog.text, "Disconnecting Computer2 from Computer3 should be logged."