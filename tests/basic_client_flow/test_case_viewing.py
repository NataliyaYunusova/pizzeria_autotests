import logging
import allure
from src.helpers.utils import click_slider, hover_pizza

logger = logging.getLogger(__name__)


@allure.parent_suite('Автотесты на Python. Финальная работа')
@allure.suite("Основной флоу клиента")
class TestBasicFlow:
    @allure.sub_suite("Основные проверки")
    @allure.title('Кейс №2. Проверка работы слайдера просмотра пицц')
    def test_case_2(self, go_to_url, page, give_pizzas, give_pizza_name):
        logger.info("Кейс №2. Проверка работы слайдера просмотра пицц")

        go_to_url("Главная", "https://pizzeria.skillbox.cc/")

        pizzas_1 = give_pizzas()
        count = pizzas_1.count()
        name_0 = give_pizza_name(pizzas_1, 0)
        name_1 = give_pizza_name(pizzas_1, 1)

        hover_pizza(pizzas_1, count - 1, "last")
        click_slider(page, "//a[@aria-label='next']")

        pizzas_2 = give_pizzas()

        with allure.step("Проверить, что слайдер сдвинулся вправо"):
            text_2 = give_pizza_name(pizzas_2, 0)
            assert name_1 == text_2

        hover_pizza(pizzas_2, 0, "first")
        click_slider(page, "//a[@aria-label='previous']")

        pizzas_3 = give_pizzas()

        with allure.step("Проверить, что слайдер сдвинулся влево"):
            name_3 = give_pizza_name(pizzas_3, 0)
            assert name_0 == name_3

    @allure.sub_suite("Основные проверки")
    @allure.title('Кейс №3. Проверка возможности просмотреть детальную информацию о пицце')
    def test_case_3(self, go_to_url, page, choice_random_index, give_pizzas, give_pizza_name):
        logger.info("Кейс №3. Проверка возможности просмотреть детальную информацию о пицце")

        go_to_url("Главная", "https://pizzeria.skillbox.cc/")

        pizzas = give_pizzas()

        pizza_index = choice_random_index(pizzas)

        with allure.step("Нажать на любую пиццу"):
            pizza = pizzas.nth(pizza_index)
            name_pizza_before = give_pizza_name(pizzas, pizza_index)
            logger.debug(f"Название случайно выбранной пиццы: {name_pizza_before.lower()}")
            pizza.click()

        name_pizza_after = page.locator("h1.product_title.entry-title").inner_text()
        logger.debug(f"Название пиццы на открывшейся странице: {name_pizza_after.lower()}")

        with allure.step("Проверить что название пиццы на открывшейся странице совпадает с выбранной ранее пиццей"):
            assert name_pizza_before.lower() == name_pizza_after.lower()
