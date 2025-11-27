import pytest
import os
import networkx as nx
from network import Network
from unittest.mock import patch, mock_open


@pytest.fixture
def network():
    """Fixture to create a Network instance for testing."""
    return Network()


def test_init(network):
    """Test the initialization of the Network class."""
    assert isinstance(network.computers, nx.Graph), "Network should initialize with a Graph instance."


def test_add_computer(network):
    """Test adding a computer to the network."""
    network.add_computer("Computer1")
    assert "Computer1" in network.computers.nodes, "Computer1 should be added to the network."


def test_add_link(network):
    """Test adding a link between two computers."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    assert network.computers.has_edge("Computer1", "Computer2"), "Link should exist between Computer1 and Computer2."
    assert network.computers["Computer1"]["Computer2"]["time"] == 10, "Link should have correct time attribute."


def test_remove_link(network):
    """Test removing a link between two computers."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    network.remove_link("Computer1", "Computer2")
    assert not network.computers.has_edge("Computer1", "Computer2"), "Link should be removed between Computer1 and Computer2."


def test_remove_nonexistent_link(network):
    """Test removing a link that does not exist."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    with patch('builtins.print') as mocked_print:
        network.remove_link("Computer1", "Computer2")
        mocked_print.assert_called_once_with("No link exists between Computer1 and Computer2")


def test_get_network_statistics(network):
    """Test retrieving network statistics."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    stats = network.get_network_statistics()
    assert stats["Total Servers"] == 2, "Total Servers should be 2."
    assert stats["Total Connections"] == 1, "Total Connections should be 1."
    assert stats["Server Most Connected"] == "Computer1", "Server Most Connected should be Computer1."
    assert stats["Average Trip Time"] == 10, "Average Trip Time should be 10."


def test_get_network_statistics_empty(network):
    """Test retrieving network statistics for an empty network."""
    stats = network.get_network_statistics()
    assert stats["Total Servers"] == 0, "Total Servers should be 0 for an empty network."
    assert stats["Total Connections"] == 0, "Total Connections should be 0 for an empty network."
    assert stats["Server Most Connected"] is None, "Server Most Connected should be None for an empty network."
    assert stats["Average Trip Time"] == 0, "Average Trip Time should be 0 for an empty network."


def test_log_action():
    """Test logging an action to the log file."""
    with patch("builtins.open", mock_open()) as mocked_file:
        with patch("builtins.print") as mocked_print:
            network = Network()
            network.log_action("Test action")
            mocked_file.assert_called_once_with("network_actions.log", "a")
            mocked_file().write.assert_called_once()
            mocked_print.assert_called_once()
            log_message = mocked_file().write.call_args[0][0]
            assert "Test action" in log_message, "Log should contain the action description."
            assert "Logged action:" in mocked_print.call_args[0][0], "Print should confirm the action was logged."