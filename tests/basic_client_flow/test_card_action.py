import random
import logging

import allure

from src.helpers.utils import get_float_price
from src.helpers.add_to_cart import add_pizza_in_basket, add_border


logger = logging.getLogger(__name__)


@allure.parent_suite('Автотесты на Python. Финальная работа')
@allure.suite("Основной флоу клиента")
class TestBasicFlow:
    @allure.sub_suite("Основные проверки")
    @allure.title('Кейс №1. Проверка возможности добавления товара в корзину')
    def test_case_1(self, go_to_url, page, choice_random_index, give_pizzas, give_pizza_name):
        logger.info("Кейс №1. Проверка возможности добавления товара в корзину")

        price_pizza = add_pizza_in_basket(page, go_to_url, give_pizzas, choice_random_index, give_pizza_name)

        with allure.step("Найти сумму товаров в корзине"):
            price_basket = get_float_price(page, "a.cart-contents", text="Сумма товаров в корзине")

        with allure.step("Убедиться что сумма в корзине равна стоимости выбранной пиццы"):
            assert price_pizza == price_basket

    @allure.sub_suite("Основные проверки")
    @allure.title("Кейс №6. Проверка возможности увеличить количество товара внутри корзины")
    def test_case_6(self, page, go_to_url, give_pizzas, choice_random_index, give_pizza_name):
        logger.info("Кейс №6. Проверка возможности увеличить количество товара внутри корзины")

        price_pizza = add_pizza_in_basket(page, go_to_url, give_pizzas, choice_random_index, give_pizza_name)

        go_to_url("Корзина", "https://pizzeria.skillbox.cc/cart/")

        input_quantity = page.locator("input.input-text.qty")
        quantity = int(input_quantity.get_attribute("value"))

        expected_quantity = quantity + 1
        logger.debug(f"Ожидаемое количество пицц: {expected_quantity}")
        expected_price = expected_quantity * price_pizza
        logger.debug(f"Ожидаемая сумма корзины: {expected_price}₽")

        with allure.step("Увеличить количество пицц"):
            input_quantity.focus()
            input_quantity.press("ArrowUp")
            input_quantity.press("Tab")

        with allure.step("Нажать кнопку 'Обновить корзину'"):
            update_button = page.locator("button[name='update_cart']")
            update_button.click()
            page.wait_for_timeout(1000)

        new_quantity = int(input_quantity.get_attribute("value"))
        new_price = get_float_price(
            page,
            "td.product-subtotal .woocommerce-Price-amount",
            text="Полученная сумма корзины"
        )

        with allure.step("Проверить что количество товара и его стоимость увеличились"):
            assert expected_quantity == new_quantity
            assert expected_price == new_price

    @allure.sub_suite("Основные проверки")
    @allure.title("Кейс №7. Проверка возможности удалить товар внутри корзины")
    def test_case_7(self, go_to_url, page, give_pizzas, give_pizza_name, choice_random_index):
        logger.info("Кейс №7. Проверка возможности удалить товар внутри корзины")

        border_name = random.choice(["Сырный", "Колбасный"])
        add_border(page, border_name, go_to_url, give_pizzas, give_pizza_name, choice_random_index)

        go_to_url("Корзина", "https://pizzeria.skillbox.cc/cart/")

        with allure.step("Нажать кнопку удаления товара"):
            logger.info("Нажать кнопку удаления товара")
            page.locator("td.product-remove>a.remove").click()

        with allure.step("Проверить что корзина стала пустой"):
            assert page.wait_for_selector(".cart-empty")

    @allure.sub_suite("Основные проверки")
    @allure.title('Кейс №8. Проверка возможности перейти из корзины в раздел “Десерты”')
    def test_case_8(self, go_to_url, page):
        logger.info('Кейс №8. Проверка возможности перейти из корзины в раздел “Десерты”')

        logger.info("Перейти на страницу 'Корзина'")
        go_to_url("Корзина", "https://pizzeria.skillbox.cc/cart/")

        with allure.step("Навести курсор на кнопку 'Меню'"):
            page.locator("#menu-item-389").hover()

        logger.info("Перейти в раздел 'Десерты'")
        with allure.step("Нажать кнопку 'Десерты'"):
            page.locator("#menu-item-391").click()

        new_page_text = page.locator("//h1[contains(@class, 'entry-title ak-container' )]").inner_text().lower()

        with allure.step("Проверить что открылась страница десертов"):
            assert new_page_text == "десерты"
