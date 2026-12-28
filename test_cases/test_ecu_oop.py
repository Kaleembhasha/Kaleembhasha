from drivers.ecu import BMS_ECU


def test_bms_ecu_1():

    ecu1 = BMS_ECU(
        voltage=12.5,
        temperature=35
    )

    assert ecu1.check_voltage() == "PASS"

    assert ecu1.check_temperature() == "PASS"

    assert ecu1.check_communication() == "PASS"


def test_bms_ecu_2():

    ecu2 = BMS_ECU(
        voltage=8.0,
        temperature=35
    )

    assert ecu2.check_voltage() == "FAIL"


def test_bms_ecu_3():

    ecu3 = BMS_ECU(
        voltage=12.5,
        temperature=100
    )

    assert ecu3.check_temperature() == "FAIL"

def test_battery_cell_voltage():

    ecu = BMS_ECU(
        voltage=12.5,
        temperature=35
    )

    assert ecu.check_battery_voltage(3.7) == "PASS"

    assert ecu.check_battery_voltage(4.5) == "FAIL"

    assert ecu.check_battery_voltage(2.0) == "FAIL"