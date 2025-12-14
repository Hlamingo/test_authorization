import allure
from playwright.sync_api import expect

class BasePage:
    """ Базовый класс страницы """
    def __init__(self, browser):
        self.browser = browser
    
    def open_page(self, url):
        with allure.step(f"Открывает страницу {url}"):
            self.browser.goto(url)

    def get_element(self, locator, name):
        with allure.step(f"Возвращает элемент '{name}' по локатору: {locator}"):
            return self.browser.locator(locator)

    def fill(self, locator, value, name):
        with allure.step(f"Вводит значение '{value}' в поле '{name}'"):
            element = self.get_element(locator, name)
            element.fill(value)
            return element
