import allure
import logging
import random
from faker import Faker
from .utils import input_text, click_element

logger = logging.getLogger(__name__)
faker_ru = Faker("ru_RU")
faker_en = Faker("en_US")


def generate_data_for_registration(max_length):
    while True:
        name = faker_en.first_name() + str(random.randint(100, 9999))
        email = faker_en.email()
        password = faker_en.password(length=max_length)

        if len(name) <= max_length and len(email) <= max_length:
            return name, email, password


@allure.step("Зарегистрировать нового пользователя")
def user_registration(page):

    username, email, password = generate_data_for_registration(20)

    input_text(page, locator="#reg_username", value="имя пользователя", message=username)
    input_text(page, locator="#reg_email", value="адрес почты", message=email)
    input_text(page, locator="#reg_password", value="пароль", message=password)

    click_element(page, "//button[contains(text(), 'Зарегистрироваться')]")

    return username
