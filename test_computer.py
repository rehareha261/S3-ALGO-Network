import pytest
from unittest.mock import patch, MagicMock
from computer import Computer

# Mock valid_ip function from tool module
@pytest.fixture
def mock_valid_ip():
    with patch('tool.valid_ip', return_value='192.168.1.1') as mock:
        yield mock

# Test the Computer class initialization
def test_computer_initialization(mock_valid_ip):
    computer = Computer('192.168.1.1', 'test_pc', 'desktop')
    assert computer.ip == '192.168.1.1'
    assert computer.name == 'test_pc'
    assert computer.computer_type == 'desktop'
    assert computer.page == []
    assert computer.dns_cache == {}

# Test the __str__ method for a server type computer
def test_computer_str_server(mock_valid_ip):
    computer = Computer('192.168.1.1', 'server_name', 'server')
    computer.page = ['index.html', 'about.html']
    expected_output = "192.168.1.1\nserver_name\nindex.html\nabout.html"
    assert str(computer) == expected_output

# Test the __str__ method for a non-server type computer
def test_computer_str_non_server(mock_valid_ip):
    computer = Computer('192.168.1.1', 'test_pc', 'desktop')
    expected_output = "PC: Test_pc"
    assert str(computer) == expected_output

# Test resolve_domain with a valid domain and caching mechanism
@patch('dns.resolver.Resolver.resolve')
def test_resolve_domain_valid(mock_resolve, mock_valid_ip):
    mock_answer = MagicMock()
    mock_answer[0].to_text.return_value = '93.184.216.34'
    mock_resolve.return_value = mock_answer

    computer = Computer('192.168.1.1', 'test_pc', 'desktop')
    ip = computer.resolve_domain('example.com')
    assert ip == '93.184.216.34'
    assert 'example.com' in computer.dns_cache
    assert computer.dns_cache['example.com'][0] == '93.184.216.34'

# Test resolve_domain with a domain that raises an exception
@patch('dns.resolver.Resolver.resolve', side_effect=Exception("DNS resolution error"))
def test_resolve_domain_exception(mock_resolve, mock_valid_ip):
    computer = Computer('192.168.1.1', 'test_pc', 'desktop')
    ip = computer.resolve_domain('invalid_domain')
    assert ip is None
    assert 'invalid_domain' not in computer.dns_cache

# Test resolve_domain with cache hit
@patch('dns.resolver.Resolver.resolve')
def test_resolve_domain_cache_hit(mock_resolve, mock_valid_ip):
    computer = Computer('192.168.1.1', 'test_pc', 'desktop')
    computer.dns_cache['example.com'] = ('93.184.216.34', time.time())
    ip = computer.resolve_domain('example.com')
    assert ip == '93.184.216.34'
    mock_resolve.assert_not_called()

# Test resolve_domain with cache miss due to timeout
@patch('dns.resolver.Resolver.resolve')
def test_resolve_domain_cache_miss_due_to_timeout(mock_resolve, mock_valid_ip):
    mock_answer = MagicMock()
    mock_answer[0].to_text.return_value = '93.184.216.34'
    mock_resolve.return_value = mock_answer

    computer = Computer('192.168.1.1', 'test_pc', 'desktop')
    computer.dns_cache['example.com'] = ('93.184.216.34', time.time() - 3601)  # Cache expired
    ip = computer.resolve_domain('example.com')
    assert ip == '93.184.216.34'
    mock_resolve.assert_called_once()