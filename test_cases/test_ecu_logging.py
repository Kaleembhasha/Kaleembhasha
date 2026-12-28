import pytest

from drivers.ecu import BMS_ECU
from config.logger_config import get_logger


logger = get_logger("BMS_VALIDATION")


@pytest.mark.parametrize(
    "voltage, expected",
    [
        (12.5, "PASS"),
        (12.0, "PASS"),
        (8.0, "FAIL"),
        (17.0, "FAIL")
    ]
)


def test_ecu_voltage_with_logging(voltage, expected):

    logger.info("================================")

    logger.info("Starting ECU voltage test")

    logger.info(f"Applied voltage: {voltage} V")

    try:

        ecu = BMS_ECU(
            voltage=voltage,
            temperature=35
        )

        actual = ecu.check_voltage()

        logger.info(f"ECU assessment: {actual}")

        assert actual == expected, (
            f"Expected {expected}, but received {actual}"
        )

        logger.info("TEST RESULT: PASS")

    except AssertionError:

        logger.exception("TEST RESULT: FAIL")

        raise

    except Exception:

        logger.exception("Unexpected ECU test error")

        raise