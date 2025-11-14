import allure
import logging

logger = logging.getLogger(__name__)


def set_price_filter(page, min_price, max_price):
    logger.debug(f"Установить диапазон цен: от {min_price} до {max_price}₽")
    with allure.step(f"Установить диапазон цен: от {min_price} до {max_price}₽"):
        page.locator("#min_price").evaluate(f"el => el.value = {min_price}")
        page.locator("#max_price").evaluate(f"el => el.value = {max_price}")

    logger.debug("Нажать кнопку 'Применить'")
    with allure.step("Нажать кнопку 'Применить'"):
        page.locator("form .button").click()

    price_label = page.locator(".price_label").inner_text()

    return price_label
