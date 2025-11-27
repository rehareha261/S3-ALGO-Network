import pytest
import os
import networkx as nx
from network import Network
from unittest.mock import patch

@pytest.fixture
def network():
    return Network()

def test_add_computer(network):
    """Test adding a single computer to the network."""
    network.add_computer("Computer1")
    assert "Computer1" in network.computers.nodes, "Computer1 should be in the network nodes"

def test_add_link(network):
    """Test adding a link between two computers."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    assert ("Computer1", "Computer2") in network.computers.edges, "Link should exist between Computer1 and Computer2"
    assert network.computers["Computer1"]["Computer2"]["time"] == 10, "Link time should be 10"

def test_remove_link(network):
    """Test removing a link between two computers."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    network.remove_link("Computer1", "Computer2")
    assert ("Computer1", "Computer2") not in network.computers.edges, "Link should be removed between Computer1 and Computer2"

def test_remove_nonexistent_link(network):
    """Test removing a link that does not exist."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    with patch('builtins.print') as mocked_print:
        network.remove_link("Computer1", "Computer2")
        mocked_print.assert_called_once_with("Error removing link: The edge Computer1-Computer2 not in graph.")

def test_draw_network(network):
    """Test drawing the network."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    with patch('matplotlib.pyplot.show') as mocked_show:
        network.draw_network()
        mocked_show.assert_called_once(), "Network graph should be displayed"

def test_export_graph_as_image(network):
    """Test exporting the network graph as an image."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    filepath = 'test_network_graph.png'
    try:
        network.export_graph_as_image(filepath=filepath, file_format='PNG')
        assert os.path.exists(filepath), "Graph image file should be created"
    finally:
        if os.path.exists(filepath):
            os.remove(filepath)

def test_export_graph_as_image_invalid_format(network):
    """Test exporting the network graph with an invalid format."""
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=10)
    with pytest.raises(ValueError):
        network.export_graph_as_image(filepath='test_network_graph.txt', file_format='TXT')