import json

def check_ecu_power(ecu_status: dict) -> bool:
    """Check if ECU power is on."""
    return ecu_status.get('power', False)

def check_vlan73_link(link_status: dict) -> bool:
    """Check if VLAN 73 Ethernet link is up."""
    return link_status.get('vlan73', {}).get('status', 'down') == 'up'

def check_flasher_locks(lock_status: dict) -> bool:
    """Check if flasher locks are not set."""
    return not lock_status.get('flasher_locks', False)

def demo() -> dict:
    """Run checks on sample data."""
    ecu_status = {'power': True}
    link_status = {'vlan73': {'status': 'up'}}
    lock_status = {'flasher_locks': False}
    return {
        'ecu_power': check_ecu_power(ecu_status),
        'vlan73_link': check_vlan73_link(link_status),
        'flasher_locks': check_flasher_locks(lock_status)
    }

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
