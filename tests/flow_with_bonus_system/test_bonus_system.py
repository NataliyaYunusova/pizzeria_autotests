import logging
import re

import allure
import pytest

from src.helpers.utils import input_text, click_element, handler_dialog
from src.helpers.placing_order import generate_data_for_order


logger = logging.getLogger(__name__)


@allure.parent_suite('Автотесты на Python. Финальная работа')
@allure.suite("Флоу с бонусной системой")
class TestBonusFlow:
    @allure.sub_suite("Проверка валидации полей формы бонусной программы")
    @allure.title("Тест№{num}. Проверка валидации поля '{field_name}'")
    @pytest.mark.parametrize(
        "num, field_selector, field_name, input_value, expected_error_text",
        [
            (1, "#bonus_username", "Имя", "1234", "Введен неверный формат имени"),
            (2, "#bonus_username", "Имя", " ", "Введен неверный формат имени"),
            (3, "#bonus_phone", "Телефон", "", 'Поле "Телефон" обязательно для заполнения'),
            (4, "#bonus_phone", "Телефон", "qwerty", "Введен неверный формат телефона"),
            (5, "#bonus_phone",  "Телефон", "25", "Введен неверный формат телефона"),
        ]
    )
    def test_field_validation(self, page, go_to_url, num, field_selector, field_name, input_value, expected_error_text):

        logger.info(f"Тест №{num}. Проверка валидации поля '{field_name}'")

        go_to_url("Бонусная программа", "https://pizzeria.skillbox.cc/bonus/")

        data = {"#bonus_username": "Константин", "#bonus_phone": "89164346250"}

        with allure.step(f"Заполнить поле '{field_name}' невалидными данными"):
            data[field_selector] = input_value
            logger.debug(f"Данные для заполнения полей: {data}")

            for selector, message in data.items():
                name = "Имя" if selector == "#bonus_username" else "Телефон"
                input_text(page, selector, name, message)

            click_element(page, "//button[contains(text(), 'Оформить карту')]", "Оформить карту")

        error_locator = page.locator(f"//div[contains(text(), '{expected_error_text}')]")

        with allure.step(f"Проверить наличие сообщения об ошибке для поля '{field_name}'"):
            assert error_locator.is_visible(), f"Ошибка для поля '{field_name}' не отображается"
            assert expected_error_text in error_locator.text_content(), (
                f"Текст ошибки для поля {field_name}: '{error_locator.text_content()}'"
            )

    @allure.sub_suite("Проверка работы формы бонусной системы")
    @allure.title("Проверка работы формы с корректными данными")
    def test_bonus_system(self, page, go_to_url):

        logger.info("Проверка работы бонусной системы")

        go_to_url("Бонусная программа", "https://pizzeria.skillbox.cc/bonus/")

        data = generate_data_for_order()

        name, phone = data["Имя"], data["Телефон"]
        phone = re.sub(r'\D', '', phone)

        input_text(page, "#bonus_username", "имя", name)
        input_text(page, "#bonus_phone", "телефон", phone)

        page.on("dialog", handler_dialog)

        click_element(page, "//button[contains(text(), 'Оформить карту')]", "Оформить карту")

        actual_text = page.locator("#bonus_main > h3").inner_text().lower()
        logger.debug(f"Текст на странице: {actual_text}")
        except_text = "ваша карта оформлена!"

        with allure.step("Убедиться что карта оформилась"):
            assert actual_text == except_text
