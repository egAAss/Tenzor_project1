"""
Тест первого сценария: переход на Tensor и проверка блоков.
"""

from pages.saby_main_page import SabyMainPage
from pages.tensor_main_page import TensorMainPage
from pages.tensor_about_page import TensorAboutPage


class TestTensorScenario1:
    """Первый сценарий: от Saby до Tensor."""

    def test_tensor_scenario_1(self, driver):
        """Выполняет все шаги первого сценария."""

        driver.get("https://saby.ru")
        saby_page = SabyMainPage(driver)
        saby_page.go_to_contacts()

        saby_page.go_to_offices()

        saby_page.click_tensor_link()

        driver.switch_to.window(driver.window_handles[-1])

        tensor_main = TensorMainPage(driver)

        assert tensor_main.is_strength_block_present(), (
            "Блок 'Сила в людях' не найден на странице"
        )

        tensor_main.click_more_link()
        assert driver.current_url == "https://tensor.ru/about", (
            f"Ожидался URL https://tensor.ru/about, "
            f"фактический: {driver.current_url}"
        )

        tensor_about = TensorAboutPage(driver)
        assert tensor_about.are_all_images_same_size(), (
            "Изображения имеют разные размеры"
        )