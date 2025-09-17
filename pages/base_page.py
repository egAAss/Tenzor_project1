"""
Базовый класс Page Object.
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Базовый класс для всех страниц."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator):
        """Ожидает появления элемента и возвращает его."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator):
        """Ожидает появления списка элементов и возвращает их."""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click_element(self, locator):
        """Ожидает кликабельности и кликает по элементу."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def enter_text(self, locator, text):
        """Вводит текст в поле."""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_current_url(self):
        """Возвращает текущий URL."""
        return self.driver.current_url