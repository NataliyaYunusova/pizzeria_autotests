import re
import allure
import logging
from faker import Faker


logger = logging.getLogger(__name__)
faker_ru = Faker("ru_RU")
faker_en = Faker("en_US")


def hover_pizza(pizzas_locator, index_pizza, order=''):
    if order == "first":
        description = "первую"
    elif order == "last":
        description = "последнюю"
    else:
        description = "любую"
    pizza = pizzas_locator.nth(index_pizza)
    with allure.step(f" Навести курсор на {description} пиццу"):
        pizza.hover()
    logger.info(f"Навести курсор мыши на {description} пиццу")
    return pizza


def get_float_price(page, path, text="Стоимость пиццы"):
    price_text = page.locator(path).inner_text()
    price = price_text.strip("[] ").replace("₽", "").strip()
    price_float = float(price.replace(",", "."))
    logger.debug(f"{text}: {price_float}₽")

    return price_float


def extract_price_border(text):
    match = re.search(r"(\d+[.,]?\d*)", text)
    return float(match.group(1).replace(",", "."))


@allure.step("Нажать на кнопку слайдера")
def click_slider(page, path):
    page.wait_for_selector(path, state="visible")
    page.locator(path).click()


@allure.step("Получить url для случайной пиццы")
def get_random_url(url, go_to_url, give_pizzas, give_pizza_name, choice_random):
    go_to_url("Главная", url)
    pizzas = give_pizzas()
    pizza_index = choice_random(pizzas)
    pizza_name = give_pizza_name(pizzas, pizza_index)
    name_for_url = pizza_name.lower().replace(' ', '-')
    if '«' in name_for_url or '»' in name_for_url:
        name_for_url = name_for_url.replace('«', '').replace('»', '')

    new_url = f"{url}{name_for_url}/"
    return new_url


@allure.step('Добавить к пицце {border_name} борт')
def select_border_by_name(page, border_name):
    option = page.locator("select[name='board_pack'] option", has_text=border_name)
    option_value = option.get_attribute("value")
    page.locator("select[name='board_pack']").select_option(option_value)


def input_text(page, locator, value, message):
    page.locator(locator).click()
    with allure.step(f'Ввести {value}: "{message}"'):
        page.locator(locator).type(message, delay=50)
    logger.debug(f"{value.capitalize()}: {message}")


def click_element(page, locator, text="кнопку Зарегистрироваться"):
    with allure.step(f"Нажать '{text}'"):
        page.locator(locator).click()


def handler_dialog(dialog):
    dialog.accept()
    logger.debug("Аллерт принят")
