"""
Главная страница saby.ru — обновлённая версия для актуального интерфейса.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time


class SabyMainPage(BasePage):
    """Главная страница Saby."""

    CONTACTS_LINK = (
        By.XPATH,
        '//div[contains(text(), "Контакты")]'
    )
    OFFICES_LINK = (
        By.XPATH,
        '//a[@href="/contacts"]'
    )
    TENSOR_LINK = (
        By.XPATH,
        '//a[@title="tensor.ru" and contains(@href, "tensor.ru")]'
    )
    DOWNLOAD_FOOTER_LINK = (
        By.XPATH,
        '//a[contains(text(), "Скачать локальные версии") and contains(@href, "/download")]'
    )

    def go_to_contacts(self):
        """Переход в раздел 'Контакты'."""
        self.click_element(self.CONTACTS_LINK)

    def go_to_offices(self):
        """Переход в раздел 'Еще 13 офисов в регионе'."""
        self.click_element(self.OFFICES_LINK)

    def click_tensor_link(self):
        """Клик по баннеру Тензор"""
        self.click_element(self.TENSOR_LINK)

    def go_to_download_page(self):
        """Переход на страницу загрузок через футер."""
        # 1. Скроллим в самый низ страницы
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)  # Ждём загрузки футера

        # 2. Находим и кликаем по ссылке через JavaScript
        link = self.find_element(self.DOWNLOAD_FOOTER_LINK)
        self.driver.execute_script("arguments[0].click();", link)