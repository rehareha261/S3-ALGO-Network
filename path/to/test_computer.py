import pytest
from unittest.mock import patch
from path.to.computer import Computer, filter_servers

# Mock for valid_ip function
def mock_valid_ip(ip):
    if not isinstance(ip, str) or not ip:
        raise ValueError("Invalid IP address")
    return ip

@pytest.fixture
def valid_ip_mock():
    with patch('path.to.computer.valid_ip', side_effect=mock_valid_ip):
        yield

@pytest.fixture
def sample_computers(valid_ip_mock):
    return [
        Computer(ip="192.168.1.1", name="Server1", computer_type="server"),
        Computer(ip="192.168.1.2", name="Server2", computer_type="server"),
        Computer(ip="192.168.1.3", name="PC1", computer_type="pc"),
        Computer(ip="192.168.1.4", name="Server3", computer_type="server"),
    ]

def test_computer_initialization(valid_ip_mock):
    # Test valid initialization
    computer = Computer(ip="192.168.1.1", name="TestPC", computer_type="pc")
    assert computer.ip == "192.168.1.1"
    assert computer.name == "TestPC"
    assert computer.computer_type == "pc"
    assert computer.page == []

    # Test invalid IP
    with pytest.raises(ValueError):
        Computer(ip="", name="InvalidPC", computer_type="pc")

def test_computer_str(valid_ip_mock):
    # Test __str__ for server
    server = Computer(ip="192.168.1.1", name="Server1", computer_type="server")
    server.page = ["Page1", "Page2"]
    expected_str = "192.168.1.1\nServer1\nPage1\nPage2"
    assert str(server) == expected_str

    # Test __str__ for PC
    pc = Computer(ip="192.168.1.2", name="pc1", computer_type="pc")
    expected_str = "PC: Pc1 [192.168.1.2]"
    assert str(pc) == expected_str

def test_filter_servers(sample_computers):
    # Test filtering by computer_type
    servers = filter_servers(sample_computers)
    assert len(servers) == 3
    assert all(server.computer_type == "server" for server in servers)

    # Test filtering by continent (name)
    servers = filter_servers(sample_computers, continent="Server1")
    assert len(servers) == 1
    assert servers[0].name == "Server1"

    # Test filtering by min_load
    sample_computers[0].page = ["Page1"]
    servers = filter_servers(sample_computers, min_load=1)
    assert len(servers) == 1
    assert servers[0].name == "Server1"

    # Test filtering by max_pages
    sample_computers[1].page = ["Page1", "Page2", "Page3"]
    servers = filter_servers(sample_computers, max_pages=2)
    assert len(servers) == 1
    assert servers[0].name == "Server1"

    # Test filtering with no results
    servers = filter_servers(sample_computers, continent="NonExistent")
    assert len(servers) == 0