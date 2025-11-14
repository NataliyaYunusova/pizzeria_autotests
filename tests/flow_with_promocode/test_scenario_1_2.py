import logging

import allure
import pytest

from src.helpers.placing_promocode import placing_promocode


logger = logging.getLogger(__name__)


@allure.parent_suite('Автотесты на Python. Финальная работа')
@allure.suite("Флоу с промокодом")
class TestPromoFlow:
    @allure.sub_suite("Применение промокода")
    @allure.title("Сценарий №{case_num}. Проверка применения промокода {promo}")
    @pytest.mark.parametrize("case_num, promo, is_valid", [
        (1, "GIVEMEHALYAVA", True),
        (2, "DC120", False),
    ])
    def test_promo(self, page, give_pizzas, go_to_url, give_pizza_name, choice_random_index, case_num, promo, is_valid):
        logger.info(f"Сценарий №{case_num}. Проверка применения промокода {promo}")

        price = placing_promocode(page, go_to_url, give_pizzas, choice_random_index, give_pizza_name, promo)

        if is_valid:
            expected_price = round(price["price_pizza"] * 0.9, 2)
            logger.debug(f"Ожидаемая стоимость пиццы с промокодом: {expected_price}₽")

            with allure.step("Убедиться что появилось сообщение об успешном применении промокода"):
                expected_text = "Купон успешно применен"
                actual_text = page.locator("//div[@class='woocommerce-message']").inner_text()
                assert actual_text == expected_text, f"Текст сообщения о применении купона: {actual_text}"

            with allure.step("Убедиться что скидка применилась"):
                assert price["actual_price"] == expected_price

        else:
            logger.debug(f'Промокод невалиден, цена не должна измениться: {price["price_pizza"]}₽')

            with allure.step("Убедиться что появилось сообщение о неверном промокоде"):
                expected_text = "Неверный купон."
                actual_text = page.locator("//ul[@class='woocommerce-error']").inner_text()
                assert actual_text == expected_text, f"Текст сообщения о применении купона: {actual_text}"

            with allure.step("Убедиться что скидка не применилась"):
                assert price["actual_price"] == price["price_pizza"]
