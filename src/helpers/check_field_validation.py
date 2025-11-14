import logging
import allure

logger = logging.getLogger(__name__)


@allure.step("Проверить наличие валидации полей формы")
def check_field_validation(page, expected_error_text, field_name):

    logger.info("Проверить наличие валидации полей формы")
    with allure.step(f"Проверить наличие ошибки для поля '{field_name}'"):
        error_locator = page.locator(f"//div[contains(text(), '{expected_error_text}')]")

        with allure.step("Проверить наличие сообщения об ошибке"):
            assert error_locator.is_visible(), f"Ошибка для поля {field_name} не отображается"
            assert expected_error_text in error_locator.text_content(), (
                f"Текст ошибки для поля {field_name}: '{error_locator.text_content()}'"
            )
