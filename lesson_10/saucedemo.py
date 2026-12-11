import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    """Страница авторизации."""

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу.

        :param driver: экземпляр веб-драйвера
        :return: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Авторизоваться: логин {username}")
    def login(self, username: str, password: str) -> None:
        """Вводит логин и пароль и нажимает кнопку входа.

        :param username: имя пользователя
        :param password: пароль
        :return: None
        """
        self.wait.until(
            EC.presence_of_element_located((By.ID, "user-name"))
        ).send_keys(username)
        self.wait.until(
            EC.presence_of_element_located((By.ID, "password"))
        ).send_keys(password)
        self.wait.until(
            EC.element_to_be_clickable((By.ID, "login-button"))
        ).click()


class HomePage:
    """Главная страница магазина."""

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу.

        :param driver: экземпляр веб-драйвера
        :return: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Добавить товар в корзину: {product_id}")
    def add_to_cart(self, product_id: str) -> None:
        """Нажимает кнопку добавления товара в корзину.

        :param product_id: id кнопки добавления товара
        :return: None
        """
        self.wait.until(
            EC.element_to_be_clickable((By.ID, product_id))
        ).click()

    @allure.step("Перейти в корзину")
    def go_to_cart(self) -> None:
        """Открывает страницу корзины.

        :return: None
        """
        self.wait.until(
            EC.element_to_be_clickable(
                (By.CLASS_NAME, "shopping_cart_link")
            )
        ).click()


class CartPage:
    """Страница корзины."""

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу.

        :param driver: экземпляр веб-драйвера
        :return: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Перейти к оформлению заказа")
    def go_to_checkout(self) -> None:
        """Нажимает кнопку Checkout.

        :return: None
        """
        self.wait.until(
            EC.element_to_be_clickable((By.ID, "checkout"))
        ).click()


class CheckoutPage:
    """Страница оформления заказа."""

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу.

        :param driver: экземпляр веб-драйвера
        :return: None
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Заполнить форму: {first_name} {last_name} {zip_code}")
    def fill_form(
        self, first_name: str, last_name: str, zip_code: str
    ) -> None:
        """Заполняет форму с данными покупателя.

        :param first_name: имя
        :param last_name: фамилия
        :param zip_code: почтовый индекс
        :return: None
        """
        self.wait.until(
            EC.presence_of_element_located((By.ID, "first-name"))
        ).send_keys(first_name)
        self.wait.until(
            EC.presence_of_element_located((By.ID, "last-name"))
        ).send_keys(last_name)
        self.wait.until(
            EC.presence_of_element_located((By.ID, "postal-code"))
        ).send_keys(zip_code)

    @allure.step("Перейти к итоговой странице заказа")
    def go_to_summary(self) -> None:
        """Нажимает кнопку Continue.

        :return: None
        """
        self.wait.until(
            EC.element_to_be_clickable((By.ID, "continue"))
        ).click()

    @allure.step("Получить итоговую сумму заказа")
    def get_total(self) -> str:
        """Возвращает текст с итоговой суммой заказа.

        :return: строка вида "Total: $58.29"
        """
        return self.wait.until(
            EC.presence_of_element_located(
                (By.CLASS_NAME, "summary_total_label")
            )
        ).text
