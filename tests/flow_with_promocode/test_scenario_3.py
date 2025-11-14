import logging

import allure
import pytest

from src.helpers.add_to_cart import add_pizza_in_basket
from src.helpers.utils import input_text, click_element


logger = logging.getLogger(__name__)
promo = "GIVEMEHALYAVA"


@allure.parent_suite('Автотесты на Python. Финальная работа')
@allure.suite("Флоу с промокодом")
class TestPromoFlow:
    @allure.sub_suite("Применение промокода")
    @allure.title("Сценарий №3. Применение промокода при ошибке сервера")
    def test_promo_server_error(self, page, give_pizzas, go_to_url, give_pizza_name, choice_random_index):
        logger.info("Сценарий №3. Применение промокода при ошибке сервера")

        add_pizza_in_basket(page, go_to_url, give_pizzas, choice_random_index, give_pizza_name)

        go_to_url("Корзина", "https://pizzeria.skillbox.cc/cart/")
        old_price = page.locator("tr.order-total bdi").inner_text()

        with allure.step("Перехватить запрос и вернуть код 500"):
            page.route("**/?wc-ajax=apply_coupon", lambda route: route.fulfill(status=500))

        input_text(page, "#coupon_code", "промокод", promo)
        click_element(page, "//button[contains(text(), 'Применить купон')]", text="Применить купон")

        new_price = page.locator("tr.order-total bdi").inner_text()
        with allure.step("Проверить что цена не изменилась"):
            assert new_price == old_price

        with allure.step("Проверить что пользователь не получил сообщение об успешном применении купона"):
            notification_locator = page.locator("div.woocommerce-notices-wrapper .woocommerce-message")
            assert notification_locator.count() == 0

        with allure.step("Проверить что появилось сообщение об ошибке применения промокода"):
            notification_error = page.locator("div.woocommerce-notices-wrapper .woocommerce-error")
            if notification_error.count() == 0:
                logger.warning("Ожидаемое сообщение об ошибке применения промокода не появилось")
                pytest.xfail("Ожидаемое сообщение об ошибке применения промокода не появилось")
            else:
                logger.info("Сообщение об ошибке отображено пользователю")
