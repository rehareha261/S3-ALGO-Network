import pytest
from unittest.mock import MagicMock, patch
from network import Network, Computer

@pytest.fixture
def network():
    """Fixture to create a Network instance for testing."""
    return Network()

def test_import_from_csv_success(network, tmp_path):
    """Test the successful import of computers and connections from a CSV file."""
    # Create a temporary CSV file
    csv_file = tmp_path / "network.csv"
    csv_file.write_text("192.168.1.1,192.168.1.2,192.168.1.3\n192.168.1.2,192.168.1.3\n")

    with patch.object(network, '_find_or_create_computer', wraps=network._find_or_create_computer) as mock_find_or_create:
        with patch.object(network, 'connect', wraps=network.connect) as mock_connect:
            network.import_from_csv(csv_file)

            # Check that computers were created
            assert mock_find_or_create.call_count == 5  # 3 unique IPs, but some are repeated
            assert mock_connect.call_count == 3  # 3 connections in total

def test_import_from_csv_file_not_found(network):
    """Test the import_from_csv method when the file does not exist."""
    with patch('network.logging.error') as mock_logging_error:
        network.import_from_csv("non_existent_file.csv")
        mock_logging_error.assert_called_once()
        assert "Erreur lors de l'importation depuis non_existent_file.csv" in mock_logging_error.call_args[0][0]

def test_import_from_csv_invalid_format(network, tmp_path):
    """Test the import_from_csv method with an invalid CSV format."""
    csv_file = tmp_path / "invalid_network.csv"
    csv_file.write_text("192.168.1.1\n192.168.1.2,192.168.1.3,extra_column\n")

    with patch('network.logging.error') as mock_logging_error:
        network.import_from_csv(csv_file)
        mock_logging_error.assert_called_once()
        assert "Erreur lors de l'importation depuis" in mock_logging_error.call_args[0][0]

def test_find_or_create_computer_creates_new(network):
    """Test _find_or_create_computer creates a new computer if not found."""
    ip = "192.168.1.10"
    computer = network._find_or_create_computer(ip)
    assert computer.ip == ip
    assert computer in network.computers

def test_find_or_create_computer_finds_existing(network):
    """Test _find_or_create_computer finds an existing computer."""
    ip = "192.168.1.10"
    existing_computer = Computer(ip)
    network.add_computer(existing_computer)

    found_computer = network._find_or_create_computer(ip)
    assert found_computer == existing_computer