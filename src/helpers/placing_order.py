import allure
import logging
from faker import Faker
from datetime import datetime, timedelta
from src.helpers.utils import input_text, click_element

logger = logging.getLogger(__name__)
faker_ru = Faker("ru_RU")
faker_en = Faker("en_US")


def generate_data_for_order():
    name = faker_ru.first_name()
    surname = faker_ru.last_name()
    street_name = faker_ru.street_name()
    house_number = faker_ru.building_number()
    address = f"{street_name}, д. {house_number}"
    city = faker_ru.city()
    region = faker_ru.region()
    postcode = faker_ru.postcode()
    phone_number = faker_ru.phone_number()

    result = {
        "Имя": name,
        "Фамилия": surname,
        "Адрес": address,
        "Город": city,
        "Область": region,
        "Почтовый индекс": postcode,
        "Телефон": phone_number,
    }

    return result


@allure.step("Ввести даннные для оформления заказа")
def placing_order(page):
    data = generate_data_for_order()
    input_text(page, "#billing_first_name", "имя", data["Имя"])
    input_text(page, "#billing_last_name", "фамилию", data["Фамилия"])
    input_text(page, "#billing_address_1", "адрес", data["Адрес"])
    input_text(page, "#billing_city", "город/населенный пункт", data["Город"])
    input_text(page, "#billing_state", "область", data["Область"])
    input_text(page, "#billing_postcode", "почтовый индекс", data["Почтовый индекс"])
    input_text(page, "#billing_phone", "телефон", data["Телефон"])


@allure.step("Выбрать дату доставки 'завтра'")
def date_selection(page):
    tomorrow = datetime.now() + timedelta(days=1)
    new_date = tomorrow.strftime("%Y-%m-%d")

    click_element(page, "#order_date", "на поле для ввода даты")
    page.fill("#order_date", new_date)
    actual_value = page.input_value("#order_date")

    with allure.step("Проверить что установилась нужная дата"):
        assert actual_value == new_date
