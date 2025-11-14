import allure
import pytest


@pytest.fixture()
def go_to_url(page):
    def callback(title, url):
        with allure.step(f"Перейти на страницу '{title}': {url}"):
            page.goto(url, wait_until="load")
    return callback


@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context(viewport={"width": 1920, "height": 1080})
    page = context.new_page()
    yield page
    page.close()
    context.close()
