import pytest
import os
import pickle
import networkx as nx
from unittest.mock import patch, mock_open
from network import Network

class Computer:
    def __init__(self, ip):
        self.ip = ip

@pytest.fixture
def network():
    return Network()

@pytest.fixture
def computer_a():
    return Computer(ip="192.168.1.1")

@pytest.fixture
def computer_b():
    return Computer(ip="192.168.1.2")

def test_add_computer(network, computer_a):
    network.add_computer(computer_a)
    assert computer_a in network.computers, "Computer should be added to the network"

def test_add_link(network, computer_a, computer_b):
    network.add_computer(computer_a)
    network.add_computer(computer_b)
    network.add_link(computer_a, computer_b, time=10)
    assert network.computers.has_edge(computer_a, computer_b), "Link should be added between computers"

def test_remove_link(network, computer_a, computer_b):
    network.add_computer(computer_a)
    network.add_computer(computer_b)
    network.add_link(computer_a, computer_b, time=10)
    network.remove_link(computer_a, computer_b)
    assert not network.computers.has_edge(computer_a, computer_b), "Link should be removed between computers"

def test_remove_link_nonexistent(network, computer_a, computer_b):
    network.add_computer(computer_a)
    network.add_computer(computer_b)
    # Attempt to remove a non-existent link should not raise an error
    network.remove_link(computer_a, computer_b)

def test_remove_server(network, computer_a, computer_b):
    network.add_computer(computer_a)
    network.add_computer(computer_b)
    network.add_link(computer_a, computer_b, time=10)
    network.remove_server(computer_a)
    assert computer_a not in network.computers, "Server should be removed from the network"
    assert not network.computers.has_edge(computer_a, computer_b), "All links of the removed server should be removed"

def test_save_network(network, computer_a, tmp_path):
    network.add_computer(computer_a)
    filename = tmp_path / "network.pkl"
    network.save_network(filename)
    assert os.path.exists(filename), "Network file should be saved"

def test_load_network(network, computer_a, tmp_path):
    # Save a network first
    network.add_computer(computer_a)
    filename = tmp_path / "network.pkl"
    network.save_network(filename)

    # Load the network
    new_network = Network()
    new_network.load_network(filename)
    assert computer_a in new_network.computers, "Network should be loaded with the saved computer"

def test_log_action(network, computer_a):
    with patch("builtins.open", mock_open()) as mocked_file:
        network.add_computer(computer_a)
        mocked_file.assert_called_once_with("network_log.txt", "a")
        handle = mocked_file()
        handle.write.assert_called()

def test_display_network(network, computer_a):
    network.add_computer(computer_a)
    with patch("matplotlib.pyplot.show") as mock_show:
        network.display_network()
        mock_show.assert_called_once()