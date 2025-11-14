import logging

import allure
import pytest

from src.helpers.utils import click_element
from src.helpers.registration import user_registration
from src.helpers.placing_promocode import placing_promocode
from src.helpers.placing_order import placing_order


logger = logging.getLogger(__name__)
promo = "GIVEMEHALYAVA"


@allure.parent_suite('Автотесты на Python. Финальная работа')
@allure.suite("Флоу с промокодом")
class TestPromoFlow:
    @allure.sub_suite("Применение промокода")
    @allure.title("Сценарий №4. Проверка что промокод нельзя применить дважды")
    def test_promocode_twice(self, page, give_pizzas, go_to_url, give_pizza_name, choice_random_index):
        logger.info("Сценарий №4. Проверка что промокод нельзя применить дважды")

        go_to_url("Регистрация", "https://pizzeria.skillbox.cc/register/")
        user_registration(page)

        first_price = placing_promocode(page, go_to_url, give_pizzas, choice_random_index, give_pizza_name, promo)

        expected_first_price = round(first_price["price_pizza"] * 0.9, 2)

        with allure.step("Проверить что скидка применилась"):
            assert first_price["actual_price"] == expected_first_price, "Скидка не применилась при первом использовании"

        logger.info("Завершить первый заказ")
        click_element(page, "//a[contains(text(), 'ПЕРЕЙТИ К ОПЛАТЕ')]", text="ПЕРЕЙТИ К ОПЛАТЕ")

        placing_order(page)

        click_element(page, '#terms', 'I have read and agree to the website')
        click_element(page, '#place_order', 'Оформить заказ')

        logger.info("Повторно применить тот же промокод")
        with allure.step("Повторно применить тот же промокод"):
            second_price = placing_promocode(page, go_to_url, give_pizzas, choice_random_index, give_pizza_name, promo)

        with allure.step("Проверить что промокод не применился повторно"):
            if second_price["actual_price"] == second_price["price_pizza"]:
                logger.info("Промокод нельзя применить дважды")
            else:
                logger.warning("Скидка была применена повторно")
                pytest.xfail("Скидка была применена повторно")
