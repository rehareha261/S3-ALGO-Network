import pytest
import networkx as nx
from network import Network

def test_add_computer():
    network = Network()
    network.add_computer("Computer1")
    assert "Computer1" in network.computers.nodes, "Computer1 should be added to the network"

def test_add_link():
    network = Network()
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", 10)
    assert network.computers.has_edge("Computer1", "Computer2"), "Link should be added between Computer1 and Computer2"

def test_remove_link():
    network = Network()
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", 10)
    network.remove_link("Computer1", "Computer2")
    assert not network.computers.has_edge("Computer1", "Computer2"), "Link should be removed between Computer1 and Computer2"

def test_remove_nonexistent_link():
    network = Network()
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    # Capture the print output
    with pytest.raises(nx.NetworkXError):
        network.remove_link("Computer1", "Computer2")

def test_simulate_latency():
    network = Network()
    latency = network.simulate_latency(2, 100)
    assert latency >= 0, "Simulated latency should be non-negative"
    assert isinstance(latency, float), "Simulated latency should be a float"

def test_measure_latency():
    network = Network()
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_link("Computer1", "Computer2", 10)
    latency = network.measure_latency("Computer1", "Computer2")
    assert latency == 10, "Latency between directly connected computers should be equal to the link time"

def test_measure_latency_no_path():
    network = Network()
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    latency = network.measure_latency("Computer1", "Computer2")
    assert latency is None, "Latency should be None if no path exists between computers"

def test_measure_latency_multiple_links():
    network = Network()
    network.add_computer("Computer1")
    network.add_computer("Computer2")
    network.add_computer("Computer3")
    network.add_link("Computer1", "Computer2", 10)
    network.add_link("Computer2", "Computer3", 5)
    latency = network.measure_latency("Computer1", "Computer3")
    assert latency == 15, "Latency should be the sum of the shortest path times"