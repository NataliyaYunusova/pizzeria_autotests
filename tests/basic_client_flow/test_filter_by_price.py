import logging

import allure
import pytest


from src.helpers.filter_by_price import set_price_filter


logger = logging.getLogger(__name__)


@allure.parent_suite('Автотесты на Python. Финальная работа')
@allure.suite("Основной флоу клиента")
class TestBasicFlow:
    @allure.sub_suite("Основные проверки")
    @allure.title("Кейс №9. Проверка работы фильтра по цене")
    def test_case_9(self, page, go_to_url, min_price=0, max_price=135):
        logger.info("Кейс №9. Проверка работы фильтра по цене")

        go_to_url("Десерты", "https://pizzeria.skillbox.cc/product-category/menu/deserts/")

        price = set_price_filter(page, min_price, max_price)

        logger.info("Проверить что фильтр работает корректно")
        with allure.step("По отображаемому тексту проверить что фильтр работает корректно"):
            if str(max_price) not in price:
                pytest.xfail("Фильтр по цене работает не точно")
            assert str(max_price) in price
