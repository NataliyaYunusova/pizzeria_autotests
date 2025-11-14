import allure
import logging
from faker import Faker
from .utils import (
    hover_pizza,
    get_random_url,
    get_float_price,
    extract_price_border,
    select_border_by_name
)
from playwright.sync_api import expect


logger = logging.getLogger(__name__)
faker_ru = Faker("ru_RU")
faker_en = Faker("en_US")


@allure.step('Добавить любую пиццу в корзину')
def add_pizza_in_basket(page, go_to_url, give_pizzas, choice_random_index, give_pizza_name):
    go_to_url("Главная", "https://pizzeria.skillbox.cc/")

    pizzas = give_pizzas()

    pizza_index = choice_random_index(pizzas)
    pizza = hover_pizza(pizzas, pizza_index)
    pizza_name = give_pizza_name(pizzas, pizza_index)
    logger.debug(f"Выбрана '{pizza_name}'")

    buttons = pizza.locator("a[href*='?add-to-cart']").element_handles()

    old_price_basket = page.locator("a.cart-contents").inner_text()

    with allure.step('Нажать появившуюся кнопку "В корзину"'):
        for el in buttons:
            opacity = page.evaluate("el => getComputedStyle(el).opacity", el)
            if float(opacity) > 0:
                el.click()
                break

    with allure.step("Найти стоимость выбранной пиццы"):
        price_pizza = get_float_price(pizza, ".price .amount")

    with allure.step("Подождать обновления корзины"):
        expect(page.locator("a.cart-contents")).not_to_have_text(old_price_basket, timeout=5000)

    return price_pizza


@allure.step('Добавить в корзину пиццу с бортом')
def add_border(page, border_name, go_to_url, give_pizzas, give_pizza_name, choice_random_index_pizza):
    url = "https://pizzeria.skillbox.cc/"
    url_pizza = get_random_url(url, go_to_url, give_pizzas, give_pizza_name, choice_random_index_pizza)
    go_to_url("Главная", url_pizza)

    price_before = get_float_price(page, "a.cart-contents", text="Стоимость корзины до добавления пиццы")
    price_pizza = get_float_price(page, "p.price .woocommerce-Price-amount bdi")

    price_border_text = page.locator(f"//option[contains(text(), '{border_name}')]").inner_text()
    price_border = extract_price_border(price_border_text)
    logger.debug(f"Стоимость борта: {price_border}")

    select_border_by_name(page, border_name)

    page.locator("//button[@class='single_add_to_cart_button button alt']").click()
    price_after = get_float_price(page, "a.cart-contents", text="Стоимость корзины после добавления пиццы с бортом")

    return {
        "price_before": price_before,
        "price_after": price_after,
        "price_pizza": price_pizza,
        "price_border": price_border,
        "url_pizza": url_pizza
    }
