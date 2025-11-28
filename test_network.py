import pytest
from network import Network
from computer import Computer


def test_dns_cache_hit():
    server = Computer(ip="192.168.1.1", name="Server1", computer_type="server")
    network = Network()
    network.add_computer(server)
    
    result1 = server.resolve("example.com")
    result2 = server.resolve("example.com")

    assert result1 == "93.184.216.34"
    assert result2 == result1  # Should be a cache hit


def test_dns_resolution_through_network():
    client = Computer(ip="192.168.1.2", name="Client")
    server = Computer(ip="192.168.1.1", name="Server1", computer_type="server")
    network = Network()
    network.add_computer(client)
    network.add_computer(server)
    network.add_link(client, server, time=10)

    result = network.query_dns(client, "example.com")
    assert result == "93.184.216.34"