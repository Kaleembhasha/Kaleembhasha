import pytest

from drivers.ecu import BMS_ECU


@pytest.fixture
def bms_ecu():

    print("\nECU SETUP: Initializing BMS ECU")

    ecu = BMS_ECU(
        voltage=12.5,
        temperature=35
    )

    yield ecu

    print("\nECU TEARDOWN: Closing BMS ECU test")