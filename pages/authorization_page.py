from pages.base_page import BasePage
from playwright.sync_api import expect
import allure

class AuthorizationPage(BasePage):
    """ Класс старницы авторизации """

    AUTH_FORM = "div.login-box"
    USERNAME_FIELD = "[data-test='username']"
    PASSWORD_FIELD = "[data-test='password']"
    LOGIN_BUTTON = "[data-test='login-button']"
    ITEM_BLOCK = "[data-test='inventory-list']"
    LOGIN_ERROR_MESSAGE = ".error-message-container"
    INVENTORY_URL = "/inventory.html"

    def __init__(self, browser):
        super().__init__(browser)
        self.base_url = "https://www.saucedemo.com"

    def open_auth_page(self):
        with allure.step("Открывает страницу авторизации"):
            self.open_page(self.base_url)
            auth_form = self.get_element(self.AUTH_FORM, "Форма авторизации")
            expect(auth_form).to_be_visible()

    def enter_username(self, username):
        with allure.step("Вводит имя пользователя в поле 'Username'"):
            username_field = self.fill(locator=self.USERNAME_FIELD,name='Username', value=username)
            expect(username_field).to_have_value(username)

    def enter_password(self, password):
        with allure.step("Вводит пароль в поле 'Password'"):
            password_field = self.fill(locator=self.PASSWORD_FIELD,name='Password', value=password)
            expect(password_field).to_have_value(password)

    def click_login_button(self):
        with allure.step("Кликает на кнопку 'Login'"):
            login_button = self.get_element(self.LOGIN_BUTTON, "Login")
            login_button.click()

    def check_error_message(self):
        with allure.step("Проверяет наличие ошибки авторизации"):
            error_message = self.get_element(self.LOGIN_ERROR_MESSAGE, 'Сообщение об ошибке авторизации')
            expect(error_message).not_to_be_visible()

    def check_url_changed(self):
        expected_url = f"{self.base_url}{self.INVENTORY_URL}"
        with allure.step(f"Проверяет, что текущий url был изменен на {expected_url}"):
            expect(self.browser).to_have_url(expected_url)

    def check_item_list_available(self):
        with allure.step("Проверяет, что блок с товарами отображается"):
            item_block = self.get_element(self.ITEM_BLOCK, "Блок с товарами")
            expect(item_block).to_be_visible()