import pytest
import datetime
import os

from utils.driver_factory import get_driver


@pytest.fixture
def driver():

    driver = get_driver()

    yield driver

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            try:
                os.makedirs("reports/screenshots", exist_ok=True)
                timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
                driver.save_screenshot(
                    f"reports/screenshots/{item.name}_{timestamp}.png"
                )
            except Exception as exc:
                print(f"\n[WARN] No se pudo guardar la captura: {exc}")