import pytest
from unittest.mock import patch, MagicMock
from path.to.main import build_network, main_menu, display_all_servers, filter_and_display_servers
from computer import Computer, filter_servers
from network import Network
from page import Page
from tool import valid_ip

@pytest.fixture
def sample_network():
    """Fixture to create a sample network for testing."""
    return build_network()

def test_build_network(sample_network):
    """Test the build_network function for correct network creation."""
    assert isinstance(sample_network, Network)
    assert len(sample_network.computers) == 2  # Ensure two computers are added
    assert sample_network.computers[0].ip == '10.168.292.133'
    assert sample_network.computers[1].ip == '10.18.222.322'

def test_display_all_servers(sample_network, capsys):
    """Test display_all_servers to ensure it prints all servers."""
    with patch('path.to.main.network', sample_network):
        display_all_servers()
        captured = capsys.readouterr()
        assert '10.168.292.133' in captured.out
        assert '10.18.222.322' in captured.out

def test_filter_and_display_servers(sample_network, capsys):
    """Test filter_and_display_servers with various inputs."""
    with patch('path.to.main.network', sample_network):
        with patch('builtins.input', side_effect=['', '', '']):
            filter_and_display_servers()
            captured = capsys.readouterr()
            assert '10.168.292.133' in captured.out
            assert '10.18.222.322' in captured.out

        with patch('builtins.input', side_effect=['South Africa', '', '']):
            filter_and_display_servers()
            captured = capsys.readouterr()
            assert '10.168.292.133' in captured.out
            assert '10.18.222.322' not in captured.out

def test_main_menu_quit():
    """Test main_menu to ensure it quits on option 3."""
    with patch('builtins.input', side_effect=['3']):
        with pytest.raises(SystemExit):
            main_menu()

def test_filter_servers():
    """Test the filter_servers function with various filters."""
    computers = [
        Computer('10.168.292.133', 'South Africa', 'server'),
        Computer('10.18.222.322', 'Reunion', 'server')
    ]
    filtered = filter_servers(computers, 'South Africa', None, None)
    assert len(filtered) == 1
    assert filtered[0].ip == '10.168.292.133'

    filtered = filter_servers(computers, '', None, None)
    assert len(filtered) == 2

def test_valid_ip():
    """Test the valid_ip function for valid and invalid IPs."""
    assert valid_ip('192.168.1.1')
    assert not valid_ip('999.999.999.999')
    assert not valid_ip('abcd')

# Additional tests for new functionality

def test_filter_servers_by_type():
    """Test filtering servers by type."""
    computers = [
        Computer('10.168.292.133', 'South Africa', 'server'),
        Computer('10.18.222.322', 'Reunion', 'client')
    ]
    filtered = filter_servers(computers, '', None, None, 'server')
    assert len(filtered) == 1
    assert filtered[0].ip == '10.168.292.133'

def test_network_modification_logging():
    """Test that network modifications are logged correctly."""
    with patch('builtins.open', new_callable=MagicMock) as mock_open:
        network = Network()
        network.add_computer(Computer('10.168.292.133', 'South Africa', 'server'))
        mock_open.assert_called_with('network_log.txt', 'a')
        handle = mock_open()
        handle.write.assert_called()