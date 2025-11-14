import logging

import allure
import pytest
from playwright.sync_api import TimeoutError

from src.helpers.utils import click_element, input_text
from src.helpers.registration import user_registration
from src.helpers.registration import generate_data_for_registration


logger = logging.getLogger(__name__)


@allure.parent_suite("Автотесты на Python. Финальная работа")
@allure.suite("Основной флоу клиента")
class TestBasicFlow:
    @allure.sub_suite("Основные проверки")
    @allure.title("Кейс №10. Регистрация на сайте через вкладку 'Мой аккаунт'")
    def test_case_10(self, page, go_to_url):
        logger.info("Кейс №10. Регистрация на сайте через вкладку 'Мой аккаунт'")

        go_to_url("Мой аккаунт", "https://pizzeria.skillbox.cc/my-account/")

        click_element(page, "//button[contains(@class, 'custom-register-button')]")

        username = user_registration(page)

        with allure.step("Убедиться что регистрация прошла успешно"):
            assert page.wait_for_selector("//div[contains(text(), 'Регистрация завершена')]")

        click_element(page, "#menu-item-30")
        page_text = page.locator("div.woocommerce-MyAccount-content").inner_text()

        with allure.step("Проверить что пользователь авторизован"):
            assert username in page_text

    @allure.sub_suite("Проверка валидации полей формы регистрации")
    @allure.title("Тест№{num}. Проверка валидации поля '{field_name}'")
    @pytest.mark.parametrize(
        "num, field_selector, field_name, input_value, expected_error_text",
        [
            (1, "#reg_username", "Имя пользователя", "", "Пожалуйста введите корректное имя пользователя"),
            (2, "#reg_username", "Имя пользователя", " ", "Пожалуйста введите корректное имя пользователя"),
            (3, "#reg_email", "Адрес почты", "@test.com", "Пожалуйста, введите корректный email"),
            (4, "#reg_email",  "Адрес почты", "", "Пожалуйста, введите корректный email"),
            (5, "#reg_password",  "Пароль", "", "Введите пароль для регистрации"),
            (6, "#reg_password",  "Пароль", "  ", "Пароль не может состоять только из пробелов"),
            (7, "#reg_password",  "Пароль", "1", "Пароль не может быть слишком коротким"),
        ]
    )
    def test_field_validation(self, page, go_to_url, num, field_selector, field_name, input_value, expected_error_text):
        logger.info(f"Тест №{num}. Проверка валидации поля '{field_name}'")

        go_to_url("Регистрация", "https://pizzeria.skillbox.cc/register/")

        us_name, us_email, us_password = generate_data_for_registration(20)

        data = {"#reg_username": us_name, "#reg_email": us_email, "#reg_password": us_password}
        logger.debug(f"Валидные данные для формы: {data}")

        with allure.step(f"Заполнить поле '{field_name}' невалидными данными"):
            data[field_selector] = input_value
            logger.debug(f"Данные для заполнения полей: {data}")

            for selector, message in data.items():
                label = selector.replace("#reg_", "").capitalize()
                input_text(page, selector, label, message)

            click_element(page, "//button[contains(text(), 'Зарегистрироваться')]", "Зарегистрироваться")

        try:
            browser_validation_msg = page.locator(field_selector).evaluate("el => el.validationMessage", timeout=1000)
        except TimeoutError:
            browser_validation_msg = ""

        if browser_validation_msg:
            with allure.step(f"Проверка встроенной валидации браузера для поля '{field_name}'"):
                logger.debug(f"Сообщение валидации поля {field_name}: {browser_validation_msg}")
                assert "Please" in browser_validation_msg
            return

        success_locator = page.locator("//div[@class='content-page']/div[text()='Регистрация завершена']")
        error_locator = page.locator("//ul[contains(@class, 'woocommerce-error')]")

        with allure.step("Проверить что регистрация не прошла"):
            if success_locator.count() > 0:
                pytest.fail(
                    f"Сообщение об успешной регистрации появилось при невалидном поле '{field_name}'. "
                    f"Ожидалась ошибка: {expected_error_text}"
                )

        with allure.step(f"Проверить наличие сообщения об ошибке для поля '{field_name}'"):
            assert error_locator.is_visible(timeout=1000), f"Ошибка для поля '{field_name}' не отображается"
            assert expected_error_text in error_locator.text_content(), (
                f"Текст ошибки для поля '{field_name}': '{error_locator.text_content()}'"
            )
