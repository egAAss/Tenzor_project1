"""
Страница загрузок saby.ru.
"""

import re
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SabyDownloadPage(BasePage):
    """Страница загрузок Saby."""

    PLUGIN_TAB = (
        By.XPATH,
        '//div[contains(@class, "controls-TabButton__caption") and contains(text(), "Saby (десктоп)")]'
    )

    DOWNLOAD_BUTTON = (
        By.XPATH,
        '//a[contains(text(), "Скачать (Exe 6.42 МБ) ")]'
    )

    FILE_SIZE_TEXT = (
        By.XPATH,
        '//a[contains(text(), "МБ") and contains(text(), "6.")]'
    )

    def switch_to_plugin_tab(self):
        """Переключается на вкладку 'СБИС Плагин'."""
        self.click_element(self.PLUGIN_TAB)

    def get_expected_file_size_mb(self):
        """Извлекает ожидаемый размер файла в МБ."""
        size_text = self.find_element(self.FILE_SIZE_TEXT).text
        match = re.search(r"(\d+\.?\d*)\s*МБ", size_text, re.IGNORECASE)
        if not match:
            raise ValueError(f"Не удалось извлечь размер: {size_text}")
        return float(match.group(1))

    def click_download_plugin(self):
        """Начинает загрузку плагина."""
        self.click_element(self.DOWNLOAD_BUTTON)