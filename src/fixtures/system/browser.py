import logging
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
import pytest
import allure


@pytest.fixture(scope="class")
def selenium_driver(pytestconfig):

    options = ChromeOptions()
    browser_name = pytestconfig.getini("browser_name")
    options.page_load_strategy = "eager"
    options.add_argument("--start-maximized")
    logging.info(f"Открываем {browser_name} браузер")
    with allure.step("Запуск браузера"):
        driver = webdriver.Remote(
            command_executor=pytestconfig.getini("selenium_url"),
            options=options
        )
    yield driver
    logging.info(f"Закрываем {browser_name} браузер")
    driver.quit()
