import os
import datetime


def take_screenshot(driver, test_name):

    os.makedirs(
        "reports/screenshots",
        exist_ok=True
    )

    timestamp = datetime.datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    file_name = (
        f"reports/screenshots/"
        f"{test_name}_{timestamp}.png"
    )

    driver.save_screenshot(file_name)

    return file_name
