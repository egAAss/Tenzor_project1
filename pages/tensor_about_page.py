"""
Страница 'О компании' tensor.ru/about.
"""

from selenium.webdriver.common.by import By
from .base_page import BasePage


class TensorAboutPage(BasePage):
    """Страница 'О компании' Tensor."""

    WORK_SECTION_IMAGES = (
        By.CSS_SELECTOR,
        'img[class*="tensor_ru-About__block3-image"]'
    )

    def get_work_images_sizes(self):
        """Возвращает список (ширина, высота) для всех изображений."""
        images = self.find_elements(self.WORK_SECTION_IMAGES)
        sizes = []
        for img in images:
            size = img.size
            sizes.append((size["width"], size["height"]))
        return sizes

    def are_all_images_same_size(self):
        """Проверяет, что все изображения одинакового размера."""
        sizes = self.get_work_images_sizes()
        if not sizes:
            return False
        first_size = sizes[0]
        return all(size == first_size for size in sizes)