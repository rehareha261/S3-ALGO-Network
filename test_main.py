import pytest
from unittest.mock import MagicMock
from main import build_network
from computer import Computer
from network import Network
from page import Page


@pytest.fixture
def network():
    """Fixture to create a Network instance."""
    return Network()


@pytest.fixture
def computer():
    """Fixture to create a Computer instance."""
    return Computer('192.168.1.1', 'Testland', 'server')


@pytest.fixture
def page():
    """Fixture to create a Page instance."""
    return Page('example.com')


def test_computer_initialization():
    """Test the initialization of a Computer object."""
    c = Computer('192.168.1.1', 'Testland', 'server')
    assert c.ip == '192.168.1.1', "IP address should be '192.168.1.1'"
    assert c.location == 'Testland', "Location should be 'Testland'"
    assert c.role == 'server', "Role should be 'server'"


def test_page_initialization():
    """Test the initialization of a Page object."""
    p = Page('example.com')
    assert p.url == 'example.com', "URL should be 'example.com'"


def test_network_add_computer(network, computer):
    """Test adding a computer to the network."""
    network.add_computer(computer)
    assert computer in network.computers, "Computer should be in the network"


def test_network_remove_computer(network, computer):
    """Test removing a computer from the network."""
    network.add_computer(computer)
    network.remove_computer(computer)
    assert computer not in network.computers, "Computer should be removed from the network"


def test_network_connect_disconnect(network, computer):
    """Test connecting and disconnecting two computers in the network."""
    computer2 = Computer('192.168.1.2', 'Testland', 'server')
    network.add_computer(computer)
    network.add_computer(computer2)
    network.connect(computer, computer2)
    assert (computer, computer2) in network.connections, "Computers should be connected"
    network.disconnect(computer, computer2)
    assert (computer, computer2) not in network.connections, "Computers should be disconnected"


def test_build_network(mocker):
    """Test the build_network function."""
    mock_network = mocker.patch('main.Network')
    mock_computer = mocker.patch('main.Computer')
    mock_page = mocker.patch('main.Page')

    build_network()

    # Verify that the Network, Computer, and Page instances are created
    mock_network.assert_called_once()
    assert mock_computer.call_count == 2, "Two computers should be created"
    assert mock_page.call_count == 2, "Two pages should be created"

    # Verify that computers are added, connected, disconnected, and removed
    network_instance = mock_network.return_value
    assert network_instance.add_computer.call_count == 2, "Two computers should be added"
    network_instance.connect.assert_called_once()
    network_instance.disconnect.assert_called_once()
    network_instance.remove_computer.assert_called_once()


def test_network_add_computer_already_exists(network, computer):
    """Test adding a computer that already exists in the network."""
    network.add_computer(computer)
    with pytest.raises(ValueError, match="Computer already exists in the network"):
        network.add_computer(computer)


def test_network_remove_computer_not_exists(network, computer):
    """Test removing a computer that does not exist in the network."""
    with pytest.raises(ValueError, match="Computer not found in the network"):
        network.remove_computer(computer)


def test_network_connect_computer_not_in_network(network, computer):
    """Test connecting computers where one is not in the network."""
    computer2 = Computer('192.168.1.2', 'Testland', 'server')
    network.add_computer(computer)
    with pytest.raises(ValueError, match="Both computers must be in the network to connect"):
        network.connect(computer, computer2)


def test_network_disconnect_computer_not_connected(network, computer):
    """Test disconnecting computers that are not connected."""
    computer2 = Computer('192.168.1.2', 'Testland', 'server')
    network.add_computer(computer)
    network.add_computer(computer2)
    with pytest.raises(ValueError, match="Computers are not connected"):
        network.disconnect(computer, computer2)