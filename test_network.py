import pytest
import networkx as nx
from unittest.mock import Mock
from network import Network

def test_add_computer():
    network = Network()
    computer = Mock(name='Computer1')
    network.add_computer(computer)
    assert computer in network.computers.nodes, "Computer should be added to the network nodes"

def test_add_link():
    network = Network()
    computer1 = Mock(name='Computer1')
    computer2 = Mock(name='Computer2')
    network.add_computer(computer1)
    network.add_computer(computer2)
    network.add_link(computer1, computer2, time=10)
    assert network.computers.has_edge(computer1, computer2), "Link should be added between the two computers"
    assert network.computers[computer1][computer2]['time'] == 10, "Link should have the correct time attribute"

def test_remove_link():
    network = Network()
    computer1 = Mock(name='Computer1')
    computer2 = Mock(name='Computer2')
    network.add_computer(computer1)
    network.add_computer(computer2)
    network.add_link(computer1, computer2, time=10)
    network.remove_link(computer1, computer2)
    assert not network.computers.has_edge(computer1, computer2), "Link should be removed between the two computers"

def test_remove_link_nonexistent():
    network = Network()
    computer1 = Mock(name='Computer1')
    computer2 = Mock(name='Computer2')
    network.add_computer(computer1)
    network.add_computer(computer2)
    try:
        network.remove_link(computer1, computer2)
    except nx.NetworkXError:
        pytest.fail("remove_link should handle non-existent links gracefully")

def test_remove_computer():
    network = Network()
    computer = Mock(name='Computer1')
    network.add_computer(computer)
    network.remove_computer(computer)
    assert computer not in network.computers.nodes, "Computer should be removed from the network nodes"

def test_remove_computer_nonexistent():
    network = Network()
    computer = Mock(name='Computer1')
    try:
        network.remove_computer(computer)
    except nx.NetworkXError:
        pytest.fail("remove_computer should handle non-existent computers gracefully")

def test_resolve_domain_in_network():
    network = Network()
    computer = Mock(name='Computer1')
    computer.resolve_domain = Mock(return_value='192.168.1.1')
    network.add_computer(computer)
    ip = network.resolve_domain_in_network('example.com')
    assert ip == '192.168.1.1', "Domain should be resolved to the correct IP address"

def test_resolve_domain_in_network_fail():
    network = Network()
    computer = Mock(name='Computer1')
    computer.resolve_domain = Mock(return_value=None)
    network.add_computer(computer)
    ip = network.resolve_domain_in_network('example.com')
    assert ip is None, "Domain resolution should fail and return None"

def test_visualize_network(mocker):
    network = Network()
    computer1 = Mock(name='Computer1')
    computer2 = Mock(name='Computer2')
    network.add_computer(computer1)
    network.add_computer(computer2)
    network.add_link(computer1, computer2, time=10)
    mock_show = mocker.patch('matplotlib.pyplot.show')
    network.visualize_network()
    mock_show.assert_called_once(), "visualize_network should call plt.show() to display the graph"