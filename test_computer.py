import pytest
from unittest.mock import patch
from computer import Computer
from tool import valid_ip

# Mock valid_ip function to bypass actual validation for testing
@pytest.fixture
def mock_valid_ip():
    with patch('computer.valid_ip', side_effect=lambda x: x):
        yield

def test_computer_initialization(mock_valid_ip):
    # Test initialization with all parameters
    comp = Computer(ip="192.168.1.1", name="TestPC", computer_type="server")
    assert comp.ip == "192.168.1.1"
    assert comp.name == "TestPC"
    assert comp.computer_type == "server"
    assert comp.page == []
    assert comp.dns_cache == {}

    # Test initialization with only IP
    comp = Computer(ip="10.0.0.1")
    assert comp.ip == "10.0.0.1"
    assert comp.name is None
    assert comp.computer_type is None

def test_computer_str_representation(mock_valid_ip):
    # Test __str__ method for server type
    comp = Computer(ip="192.168.1.1", name="Server1", computer_type="server")
    comp.page = ["Home", "About"]
    expected_output = "192.168.1.1\nServer1\nHome\nAbout"
    assert str(comp) == expected_output

    # Test __str__ method for non-server type
    comp = Computer(ip="192.168.1.2", name="clientPC")
    expected_output = "PC: Clientpc"
    assert str(comp) == expected_output

def test_resolve_domain_with_cache(mock_valid_ip):
    # Test resolve_domain with DNS cache
    comp = Computer(ip="192.168.1.1")
    comp.dns_cache = {"example.com": "93.184.216.34"}
    assert comp.resolve_domain("example.com") == "93.184.216.34"

def test_resolve_domain_without_cache(mock_valid_ip):
    # Test resolve_domain without DNS cache
    comp = Computer(ip="192.168.1.1")
    with patch.object(comp, 'query_dns', return_value="93.184.216.34") as mock_query:
        assert comp.resolve_domain("example.com") == "93.184.216.34"
        mock_query.assert_called_once_with("example.com")
        assert comp.dns_cache["example.com"] == "93.184.216.34"

def test_query_dns(mock_valid_ip):
    # Test query_dns method
    comp = Computer(ip="192.168.1.1")
    assert comp.query_dns("example.com") == "93.184.216.34"

def test_clear_dns_cache(mock_valid_ip):
    # Test clear_dns_cache method
    comp = Computer(ip="192.168.1.1")
    comp.dns_cache = {"example.com": "93.184.216.34"}
    comp.clear_dns_cache()
    assert comp.dns_cache == {}