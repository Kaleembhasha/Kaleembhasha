from config.settings import (
    ECU_NAME,
    NOMINAL_VOLTAGE,
    MIN_VOLTAGE,
    MAX_VOLTAGE
)


def test_ecu_voltage_within_limits():

    measured_voltage = 12.5

    assert MIN_VOLTAGE <= measured_voltage <= MAX_VOLTAGE

    print(f"{ECU_NAME}: Power supply test PASS")


def test_ecu_nominal_voltage():

    measured_voltage = 12.0

    assert measured_voltage == NOMINAL_VOLTAGE