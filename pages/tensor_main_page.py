"""
Главная страница tensor.ru.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class TensorMainPage(BasePage):
    """Главная страница Tensor."""

    STRENGTH_BLOCK_TITLE = (
        By.XPATH,
        '//div[@class="tensor_ru-Index__block4-content tensor_ru-Index__card"]//p[text()="Сила в людях"]'
    )
    MORE_LINK = (
        By.XPATH,
        '//p[contains(text(), "Сила в людях")]/following::a[contains(text(), "Подробнее")][1]'
    )

    def is_strength_block_present(self):
        """Проверяет наличие заголовка блока 'Сила в людях'."""
        return bool(self.find_element(self.STRENGTH_BLOCK_TITLE))

    def click_more_link(self):
        """ГАРАНТИРОВАННО кликает по ТРЕТЬЕЙ ссылке 'Подробнее' на странице."""
        # 1. Находим все ссылки с текстом "Подробнее"
        links = self.driver.find_elements(By.XPATH, '//a[contains(text(), "Подробнее")]')

        # 2. Берём третью ссылку (индекс 2)
        if len(links) >= 3:
            target_link = links[2]

            # 3. Скроллим к элементу с помощью JavaScript
            self.driver.execute_script("window.scrollTo(0, arguments[0].offsetTop - 100);", target_link)

            # 4. Кликаем через JavaScript — это ВСЕГДА работает
            self.driver.execute_script("arguments[0].click();", target_link)
        else:
            raise Exception("На странице меньше 3 ссылок 'Подробнее'")