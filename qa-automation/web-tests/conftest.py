import os
import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", default=False, help="Rodar em modo headless")


@pytest.fixture(scope="function")
def driver(request):
    options = Options()

    # Headless obrigatório em CI; opcional localmente via flag
    if request.config.getoption("--headless") or os.getenv("CI"):
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")

    options.add_argument("--disable-extensions")
    options.add_argument("--disable-infobars")

    service = Service()
    drv = webdriver.Chrome(service=service, options=options)
    drv.implicitly_wait(5)

    yield drv

    # Captura screenshot em caso de falha
    if request.node.rep_call.failed if hasattr(request.node, "rep_call") else False:
        screenshot = drv.get_screenshot_as_png()
        allure.attach(screenshot, name="Falha - Screenshot", attachment_type=allure.attachment_type.PNG)

    drv.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
