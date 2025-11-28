import pytest
from computer import Computer
from network import Network
from page import Page

def test_sort_servers_by_load():
    net = Network()
    server1 = Computer("192.168.1.1", "Server1", "server")
    server2 = Computer("192.168.1.2", "Server2", "server")
    server3 = Computer("192.168.1.3", "Server3", "server")

    page1 = Page("example.com")
    page2 = Page("example.org")
    page3 = Page("example.net")

    server1.add_page(page1)
    server1.add_page(page2)
    server2.add_page(page3)
    
    net.add_computer(server1)
    net.add_computer(server2)
    net.add_computer(server3)

    sorted_servers = net.sort_servers_by_load()
    
    assert sorted_servers[0].name == "Server1"
    assert sorted_servers[1].name == "Server2"
    assert sorted_servers[2].name == "Server3"