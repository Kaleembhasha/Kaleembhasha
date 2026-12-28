import pytest

from drivers.ecu import BMS_ECU


@pytest.mark.parametrize(
    "voltage, expected",
    [
        (12.0, "PASS"),
        (12.5, "PASS"),
        (9.0, "PASS"),
        (16.0, "PASS"),
        (8.0, "FAIL"),
        (17.0, "FAIL"),
        (5.0, "FAIL"),
    ]
)


def test_ecu_voltage_limits(voltage, expected):

    ecu = BMS_ECU(
        voltage=voltage,
        temperature=35
    )

    actual_result = ecu.check_voltage()

    assert actual_result == expected