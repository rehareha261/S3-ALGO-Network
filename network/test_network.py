import pytest
from network import Network

def test_latency_notification():
    network = Network()
    c1 = "Computer1"
    c2 = "Computer2"
    network.add_computer(c1)
    network.add_computer(c2)
    
    with pytest.raises(Exception) as e_info:
        network.add_link(c1, c2, time=250)
        assert "RED level" in str(e_info.value)
    
    network.add_link(c1, c2, time=150)
    assert "ORANGE level" in capsys.readouterr().out

    network.add_link(c1, c2, time=50)
    assert "GREEN level" in capsys.readouterr().out