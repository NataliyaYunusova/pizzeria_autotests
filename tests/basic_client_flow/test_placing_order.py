import logging

import allure

from src.helpers.utils import click_element, extract_price_border
from src.helpers.add_to_cart import add_pizza_in_basket
from src.helpers.placing_order import placing_order, date_selection
from src.helpers.registration import user_registration


from playwright.sync_api import expect


logger = logging.getLogger(__name__)


@allure.parent_suite('Автотесты на Python. Финальная работа')
@allure.suite("Основной флоу клиента")
class TestBasicFlow:
    @allure.sub_suite("Основные проверки")
    @allure.title("Кейс №11. Оформление заказа с выбором варианта оплаты 'При доставке заказа'")
    def test_case_11(self, page, go_to_url, give_pizzas, choice_random_index, give_pizza_name):
        logger.info("Кейс №11. Оформление заказа с выбором варианта оплаты 'При доставке заказа'")

        go_to_url("Регистрация", "https://pizzeria.skillbox.cc/register/")

        user_registration(page)
        old_price_basket = page.locator("a.cart-contents").inner_text()

        add_pizza_in_basket(page, go_to_url, give_pizzas, choice_random_index, give_pizza_name)
        expect(page.locator("a.cart-contents")).not_to_have_text(old_price_basket, timeout=5000)

        go_to_url("Корзина", "https://pizzeria.skillbox.cc/cart/")

        click_element(page, "//a[contains(text(), 'ПЕРЕЙТИ К ОПЛАТЕ')]", text="ПЕРЕЙТИ К ОПЛАТЕ")

        placing_order(page)

        date_selection(page)

        cost_order_text = page.locator("tr.order-total > td").inner_text()
        cost_order = extract_price_border(cost_order_text)
        logger.debug(f"Сумма заказа {cost_order} рублей")

        click_element(page, "#payment_method_cod", 'Оплата при доставке')
        click_element(page, '#terms', 'I have read and agree to the website')
        click_element(page, '#place_order', 'Оформить заказ')

        expected_page_text = "Заказ получен"
        expected_payment_method = "Оплата при доставке"

        expect(page.locator("//h2[contains(@class, 'post-title')]")).to_have_text(expected_page_text, timeout=5000)

        actual_page_text = page.locator("//h2[contains(@class, 'post-title')]").inner_text().capitalize()
        actual_payment_method = page.locator("li.woocommerce-order-overview__payment-method > strong").inner_text()

        with allure.step("Проверить что заказ отправлен в магазин"):
            assert actual_page_text == expected_page_text

        with allure.step("Убедиться что выбран способ оплаты 'Оплата наличными при доставке заказа'"):
            assert actual_payment_method == expected_payment_method

        with allure.step("Проверить что стоимость заказа больше 800 рублей"):
            assert cost_order >= 800, "Минимальная сумма заказа 800 рублей"
