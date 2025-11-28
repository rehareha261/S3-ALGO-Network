import pytest
from network import Network
from computer import Computer


def test_dns_cache():
    network = Network()
    computer = Computer('192.168.1.1', 'Server1', 'server')
    network.add_computer(computer)

    domain = 'example.com'
    first_ip = network.resolve_dns(domain)
    second_ip = network.resolve_dns(domain)

    assert first_ip == second_ip
    assert first_ip == f"{domain}_ip"

    # Simulate expiration
    network.dns_cache.ttl = 1  # set to 1 second for test
    import time
    time.sleep(2)

    third_ip = network.resolve_dns(domain)
    assert third_ip == f"{domain}_ip"
    assert third_ip != first_ip  # The record should have been refreshed

if __name__ == "__main__":
    pytest.main()