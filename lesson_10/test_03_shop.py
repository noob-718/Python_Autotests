import allure
import pytest
from selenium import webdriver

from saucedemo import LoginPage, HomePage, CartPage, CheckoutPage


@allure.feature("Покупки")
@allure.title("Оформление заказа в магазине SauceDemo")
@allure.description(
    "Авторизация, добавление трёх товаров в корзину, оформление заказа "
    "и проверка итоговой суммы."
)
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize("browser", ["firefox"])
def test_saucedemo(browser):
    driver = webdriver.Firefox()
    login_page = LoginPage(driver)
    home_page = HomePage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    with allure.step("Открыть сайт SauceDemo"):
        driver.get("https://www.saucedemo.com/")

    with allure.step("Авторизоваться"):
        login_page.login("standard_user", "secret_sauce")

    with allure.step("Добавить товары в корзину и перейти в неё"):
        home_page.add_to_cart("add-to-cart-sauce-labs-backpack")
        home_page.add_to_cart("add-to-cart-sauce-labs-bolt-t-shirt")
        home_page.add_to_cart("add-to-cart-sauce-labs-onesie")
        home_page.go_to_cart()

    with allure.step("Перейти к оформлению заказа"):
        cart_page.go_to_checkout()

    with allure.step("Заполнить данные и перейти к итогу"):
        checkout_page.fill_form("Иван", "Петров", "123456")
        checkout_page.go_to_summary()

    with allure.step("Проверить итоговую сумму"):
        total = checkout_page.get_total()
        assert total == "Total: $58.29", (
            f"Ожидали Total: $58.29, а получили {total}"
        )

    driver.quit()
