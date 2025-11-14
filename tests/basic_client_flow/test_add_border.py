import logging

import allure
import pytest

from src.helpers.add_to_cart import add_border


logger = logging.getLogger(__name__)


@allure.parent_suite('Автотесты на Python. Финальная работа')
@allure.suite("Основной флоу клиента")
class TestBasicFlow:
    @allure.sub_suite("Основные проверки")
    @allure.title("Кейс №{case_num}. Проверка возможности добавить '{border_name}' борт к пицце")
    @pytest.mark.parametrize("case_num, border_name", [
        (4, "Сырный"),
        (5, "Колбасный"),
    ])
    def test_case_4_5(self, page, border_name, go_to_url, give_pizzas, give_pizza_name, choice_random_index, case_num):
        logger.info(f"Кейс №{case_num}. Проверка возможности добавить '{border_name}' борт к пицце")

        result = add_border(page, border_name, go_to_url, give_pizzas, give_pizza_name, choice_random_index)

        with allure.step(f"Проверить что стоимость товаров увеличилась на цену пиццы и борта '{border_name}'"):
            assert result["price_after"] == result["price_before"] + result["price_pizza"] + result["price_border"]
