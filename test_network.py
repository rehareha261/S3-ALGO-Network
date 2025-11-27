import pytest
import networkx as nx
from network import Network

def test_add_computer():
    network = Network()
    network.add_computer("Computer1")
    assert "Computer1" in network.computers.nodes, "Computer1 should be added to the network."

def test_add_link():
    network = Network()
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=5)
    assert ("Computer1", "Computer2") in network.computers.edges, "Link between Computer1 and Computer2 should be added."

def test_remove_link():
    network = Network()
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", time=5)
    network.remove_link("Computer1", "Computer2")
    assert ("Computer1", "Computer2") not in network.computers.edges, "Link between Computer1 and Computer2 should be removed."

def test_remove_link_nonexistent():
    network = Network()
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    # Capture the print output
    with pytest.raises(nx.NetworkXError):
        network.remove_link("Computer1", "Computer2")

def test_calculate_hops():
    network = Network()
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_computer("Computer3")
    network.add_link("Computer1", "Computer2", time=5)
    network.add_link("Computer2", "Computer3", time=5)
    hops = network.calculate_hops("Computer1", "Computer3")
    assert hops == 1, "There should be 1 hop between Computer1 and Computer3."

def test_calculate_hops_no_path():
    network = Network()
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    hops = network.calculate_hops("Computer1", "Computer2")
    assert hops is None, "There should be no path between Computer1 and Computer2."

def test_calculate_hops_same_computer():
    network = Network()
    network.add_computer("Computer1")
    hops = network.calculate_hops("Computer1", "Computer1")
    assert hops == -1, "There should be -1 hops when source and target are the same."

def test_calculate_hops_disconnected_graph():
    network = Network()
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_computer("Computer3")
    network.add_link("Computer1", "Computer2", time=5)
    hops = network.calculate_hops("Computer1", "Computer3")
    assert hops is None, "There should be no path between Computer1 and Computer3 in a disconnected graph."