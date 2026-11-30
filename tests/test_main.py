from src.main import check_ecu_power, check_vlan73_link, check_flasher_locks, demo

def test_check_ecu_power():
    ecu_status = {'power': True}
    assert check_ecu_power(ecu_status) == True

def test_check_vlan73_link():
    link_status = {'vlan73': {'status': 'up'}}
    assert check_vlan73_link(link_status) == True

def test_check_flasher_locks():
    lock_status = {'flasher_locks': False}
    assert check_flasher_locks(lock_status) == True

def test_demo():
    result = demo()
    assert result == {
        'ecu_power': True,
        'flasher_locks': True,
        'vlan73_link': True
    }
