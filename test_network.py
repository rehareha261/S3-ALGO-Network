import pytest
from unittest.mock import Mock
from network import Network
from computer import Computer

@pytest.fixture
def setup_network():
    """Fixture to set up a basic network with computers."""
    network = Network()
    server1 = Computer(ip='192.168.1.1', computer_type='server')
    server2 = Computer(ip='192.168.1.2', computer_type='server')
    client = Computer(ip='192.168.1.3', computer_type='client')
    network.add_computer(server1)
    network.add_computer(server2)
    network.add_computer(client)
    network.add_connection(server1, server2, weight=2)
    network.add_connection(server1, client, weight=3)
    return network, server1, server2, client

def test_add_computer():
    """Test adding computers to the network."""
    network = Network()
    computer = Mock(spec=Computer)
    network.add_computer(computer)
    assert computer in network.graph.nodes, "Computer should be added to the network nodes."

def test_add_connection(setup_network):
    """Test adding connections between computers."""
    network, server1, server2, client = setup_network
    assert network.graph.has_edge(server1, server2), "Connection between server1 and server2 should exist."
    assert network.graph.has_edge(server1, client), "Connection between server1 and client should exist."

def test_total_servers(setup_network):
    """Test counting total servers in the network."""
    network, server1, server2, client = setup_network
    assert network.total_servers() == 2, "There should be 2 servers in the network."

def test_total_connections(setup_network):
    """Test counting total connections in the network."""
    network, server1, server2, client = setup_network
    assert network.total_connections() == 2, "There should be 2 connections in the network."

def test_most_connected_server(setup_network):
    """Test finding the most connected server."""
    network, server1, server2, client = setup_network
    assert network.most_connected_server() == server1.ip, "Server1 should be the most connected server."

def test_average_travel_time(setup_network):
    """Test calculating the average travel time."""
    network, server1, server2, client = setup_network
    assert network.average_travel_time() == 2.5, "Average travel time should be 2.5."

def test_display_network_statistics(capfd, setup_network):
    """Test displaying network statistics."""
    network, server1, server2, client = setup_network
    network.display_network_statistics()
    captured = capfd.readouterr()
    assert "Total Servers: 2" in captured.out, "Output should include total servers."
    assert "Total Connections: 2" in captured.out, "Output should include total connections."
    assert f"Most Connected Server: {server1.ip}" in captured.out, "Output should include most connected server."
    assert "Average Travel Time: 2.5" in captured.out, "Output should include average travel time."

def test_no_servers():
    """Test behavior when there are no servers."""
    network = Network()
    assert network.total_servers() == 0, "There should be no servers in an empty network."
    assert network.most_connected_server() == "No servers found", "No servers should be found in an empty network."

def test_no_connections():
    """Test behavior when there are no connections."""
    network = Network()
    computer = Mock(spec=Computer)
    network.add_computer(computer)
    assert network.total_connections() == 0, "There should be no connections in a network with a single computer."
    assert network.average_travel_time() == 0, "Average travel time should be 0 with no connections."