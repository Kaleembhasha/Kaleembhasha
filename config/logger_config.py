import logging
import os

os.makedirs("reports", exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format=(
        "%(asctime)s | "
        "%(levelname)s | "
        "%(name)s | "
        "%(message)s"
    ),
    handlers=[
        logging.FileHandler(
            "reports/ecu_test.log",
            mode="a"
        ),
        logging.StreamHandler()
    ],
    force=True
)


def get_logger(name):

    return logging.getLogger(name)