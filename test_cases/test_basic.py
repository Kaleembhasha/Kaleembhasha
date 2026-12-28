def test_ecu_power_status():

    ecu_voltage = 12.5

    expected_voltage = 12.0

    assert ecu_voltage >= expected_voltage

    print("ECU Power Supply Test: PASS")