import pytest
from unittest.mock import patch, MagicMock
from computer import Computer

# Mocking the valid_ip function from tool module
@pytest.fixture
def mock_valid_ip():
    with patch('tool.valid_ip', return_value='192.168.1.1') as mock:
        yield mock

def test_computer_initialization(mock_valid_ip):
    """Test the initialization of the Computer class."""
    computer = Computer(ip='192.168.1.1', name='TestPC', computer_type='server')
    
    # Assert that valid_ip was called with the correct IP
    mock_valid_ip.assert_called_once_with('192.168.1.1')
    
    # Assert that the attributes are set correctly
    assert computer.ip == '192.168.1.1'
    assert computer.name == 'TestPC'
    assert computer.computer_type == 'server'
    assert computer.page == []
    assert computer.dns_cache == {}

def test_computer_str_server(mock_valid_ip):
    """Test the __str__ method for a server type computer."""
    computer = Computer(ip='192.168.1.1', name='Server1', computer_type='server')
    computer.page = ['index.html', 'about.html']
    
    expected_output = "192.168.1.1\nServer1\nindex.html\nabout.html"
    assert str(computer) == expected_output

def test_computer_str_pc(mock_valid_ip):
    """Test the __str__ method for a PC type computer."""
    computer = Computer(ip='192.168.1.1', name='pc1', computer_type='pc')
    
    expected_output = "PC: Pc1"
    assert str(computer) == expected_output

def test_sync_dns_with_peer(mock_valid_ip):
    """Test the sync_dns_with_peer method for server computers."""
    server1 = Computer(ip='192.168.1.1', name='Server1', computer_type='server')
    server2 = Computer(ip='192.168.1.2', name='Server2', computer_type='server')
    
    server1.add_dns_entry('example.com', '93.184.216.34')
    server2.add_dns_entry('example.org', '93.184.216.35')
    
    server1.sync_dns_with_peer(server2)
    
    # Assert that DNS caches are synchronized
    assert server1.dns_cache == {'example.com': '93.184.216.34', 'example.org': '93.184.216.35'}
    assert server2.dns_cache == {'example.com': '93.184.216.34', 'example.org': '93.184.216.35'}

def test_sync_dns_with_peer_non_server(mock_valid_ip):
    """Test the sync_dns_with_peer method when one computer is not a server."""
    server = Computer(ip='192.168.1.1', name='Server', computer_type='server')
    pc = Computer(ip='192.168.1.2', name='PC', computer_type='pc')
    
    server.add_dns_entry('example.com', '93.184.216.34')
    pc.add_dns_entry('example.org', '93.184.216.35')
    
    server.sync_dns_with_peer(pc)
    
    # Assert that DNS caches are not synchronized
    assert server.dns_cache == {'example.com': '93.184.216.34'}
    assert pc.dns_cache == {'example.org': '93.184.216.35'}

def test_add_dns_entry(mock_valid_ip):
    """Test the add_dns_entry method."""
    computer = Computer(ip='192.168.1.1', name='TestPC', computer_type='pc')
    computer.add_dns_entry('example.com', '93.184.216.34')
    
    # Assert that the DNS entry is added
    assert computer.dns_cache == {'example.com': '93.184.216.34'}

def test_get_dns_entry(mock_valid_ip):
    """Test the get_dns_entry method."""
    computer = Computer(ip='192.168.1.1', name='TestPC', computer_type='pc')
    computer.add_dns_entry('example.com', '93.184.216.34')
    
    # Assert that the DNS entry is retrieved correctly
    assert computer.get_dns_entry('example.com') == '93.184.216.34'
    
    # Assert that a non-existent DNS entry returns None
    assert computer.get_dns_entry('nonexistent.com') is None