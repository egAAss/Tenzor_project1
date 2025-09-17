"""
Страница контактов saby.ru — обновлена для актуального интерфейса.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import time


class SabyContactsPage(BasePage):
    """Страница контактов Saby."""

    # Локатор региона (текст)
    REGION_DISPLAY = (By.CLASS_NAME, 'sbis_ru-Region-Chooser__text')
    # Локатор ссылки для открытия выбора региона
    REGION_CHOOSER_LINK = (By.CLASS_NAME, 'sbis_ru-Region-Chooser')
    # Локатор пункта "Камчатский край" в попапе
    KAMCHATKA_REGION_ITEM = (
        By.XPATH,
        '//span[@title="Камчатский край"]'
    )
    # Локатор списка партнёров
    PARTNERS_LIST = (By.CLASS_NAME, 'sbisru-Contacts-List__item')

    def get_current_region(self):
        """Возвращает текущий регион как строку."""
        return self.find_element(self.REGION_DISPLAY).text.strip()

    def open_region_popup(self):
        """Открывает попап выбора региона."""
        self.click_element(self.REGION_CHOOSER_LINK)

    def select_kamchatka_region(self):
        """Выбирает Камчатский край."""
        self.open_region_popup()

        # Ждём, пока элемент станет кликабельным
        wait = WebDriverWait(self.driver, 10)
        kamchatka_element = wait.until(
            EC.element_to_be_clickable(self.KAMCHATKA_REGION_ITEM)
        )

        # Скроллим к элементу
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", kamchatka_element)
        time.sleep(0.5)

        # Кликаем через JavaScript
        self.driver.execute_script("arguments[0].click();", kamchatka_element)

        # Ждём, пока страница обновится
        time.sleep(3)

    def get_partners_count(self):
        """Возвращает количество партнёров в списке."""
        partners = self.find_elements(self.PARTNERS_LIST)
        return len(partners)