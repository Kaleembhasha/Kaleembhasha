def test_ecu_voltage(bms_ecu):

    assert bms_ecu.check_voltage() == "PASS"


def test_ecu_temperature(bms_ecu):

    assert bms_ecu.check_temperature() == "PASS"


def test_ecu_communication(bms_ecu):

    assert bms_ecu.check_communication() == "PASS"
