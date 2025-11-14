import random
import pytest


@pytest.fixture()
def choice_random_index():
    def callback(pizzas):
        count = pizzas.count()
        random_index = random.randint(0, count - 1)
        return random_index
    return callback


@pytest.fixture()
def give_pizzas(page):
    def callback():
        locator_path = """
        //li[contains(@class, 'span3 wow flipInY  slick-slide slick-active') and not(contains(@class, 'slick-cloned'))]
        """
        pizzas = page.locator(locator_path)
        return pizzas
    return callback


@pytest.fixture()
def give_pizza_name():
    def callback(pizzas_locator, pizza_index):
        name = pizzas_locator.nth(pizza_index).locator("h3").inner_text()
        return name
    return callback
