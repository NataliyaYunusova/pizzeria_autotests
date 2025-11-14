import allure
import logging

from src.helpers.utils import input_text, click_element, get_float_price
from src.helpers.add_to_cart import add_pizza_in_basket

logger = logging.getLogger(__name__)


def placing_promocode(page, go_to_url, give_pizzas, choice_random_index, give_pizza_name, promo):
    price_pizza = add_pizza_in_basket(page, go_to_url, give_pizzas, choice_random_index, give_pizza_name)

    go_to_url("Корзина", "https://pizzeria.skillbox.cc/cart/")
    old_price = page.locator("tr.order-total bdi").inner_text()

    input_text(page, "#coupon_code", "промокод", promo)
    click_element(page, "//button[contains(text(), 'Применить купон')]", text="Применить купон")

    with allure.step("Подождать обновления стоимости заказа, так как уведомление появляется раньше обновления цены"):
        page.wait_for_timeout(1000)

    actual_price = get_float_price(page, "tr.order-total bdi", "Стоимость пиццы после применения промокода")

    result = {
        "price_pizza": price_pizza,
        "old_price": old_price,
        "actual_price": actual_price
    }

    return result
