import pytest
from unittest.mock import MagicMock
from main import main
from network import Network
from computer import Computer

@pytest.fixture
def setup_network():
    """Fixture to set up a basic network with three computers."""
    network = Network()
    computer_a = Computer(ip="192.168.1.1", name="Computer A", computer_type="server")
    computer_b = Computer(ip="192.168.1.2", name="Computer B", computer_type="server")
    computer_c = Computer(ip="192.168.1.3", name="Computer C", computer_type="server")
    network.add_computer(computer_a)
    network.add_computer(computer_b)
    network.add_computer(computer_c)
    network.add_link(computer_a, computer_b, time=10)
    network.add_link(computer_b, computer_c, time=15)
    return network, computer_a, computer_b, computer_c

def test_add_computer(setup_network):
    """Test adding a computer to the network."""
    network, computer_a, _, _ = setup_network
    assert computer_a in network.computers, "Computer A should be in the network."

def test_add_link(setup_network):
    """Test adding a link between computers."""
    network, computer_a, computer_b, _ = setup_network
    assert network.links[(computer_a, computer_b)] == 10, "Link between A and B should have a time of 10."

def test_calculate_hops(setup_network):
    """Test calculating the number of hops between two computers."""
    network, computer_a, _, computer_c = setup_network
    hops = network.calculate_hops(computer_a, computer_c)
    assert hops == 2, "There should be 2 hops between Computer A and Computer C."

def test_calculate_hops_no_path():
    """Test calculating hops when no path exists."""
    network = Network()
    computer_a = Computer(ip="192.168.1.1", name="Computer A", computer_type="server")
    computer_b = Computer(ip="192.168.1.2", name="Computer B", computer_type="server")
    network.add_computer(computer_a)
    network.add_computer(computer_b)
    hops = network.calculate_hops(computer_a, computer_b)
    assert hops is None, "Hops should be None when no path exists."

def test_main_function(monkeypatch):
    """Test the main function to ensure it executes without errors."""
    # Mock print to capture output
    mock_print = MagicMock()
    monkeypatch.setattr("builtins.print", mock_print)
    main()
    # Check if the print statement for hops was called
    mock_print.assert_called_with("Nombre de sauts entre Computer A et Computer C: 2")

def test_add_computer_duplicate_ip():
    """Test adding a computer with a duplicate IP address."""
    network = Network()
    computer_a = Computer(ip="192.168.1.1", name="Computer A", computer_type="server")
    computer_b = Computer(ip="192.168.1.1", name="Computer B", computer_type="server")
    network.add_computer(computer_a)
    with pytest.raises(ValueError, match="Duplicate IP address"):
        network.add_computer(computer_b)

def test_remove_computer():
    """Test removing a computer from the network."""
    network, computer_a, _, _ = setup_network()
    network.remove_computer(computer_a)
    assert computer_a not in network.computers, "Computer A should be removed from the network."

def test_remove_link():
    """Test removing a link between computers."""
    network, computer_a, computer_b, _ = setup_network()
    network.remove_link(computer_a, computer_b)
    assert (computer_a, computer_b) not in network.links, "Link between A and B should be removed."