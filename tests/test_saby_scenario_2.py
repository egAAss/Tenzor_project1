"""
Тест второго сценария: смена региона.
"""

from pages.saby_main_page import SabyMainPage
from pages.saby_contacts_page import SabyContactsPage


class TestSabyScenario2:
    """Второй сценарий: смена региона на Камчатский край."""

    def test_change_region_to_kamchatka(self, driver):
        """Выполняет все шаги второго сценария."""

        driver.get("https://saby.ru")
        saby_page = SabyMainPage(driver)
        saby_page.go_to_contacts()

        saby_page.go_to_offices()

        contacts_page = SabyContactsPage(driver)
        initial_region = contacts_page.get_current_region()
        assert initial_region, "Регион не определился автоматически"
        initial_count = contacts_page.get_partners_count()
        assert initial_count > 0, "Список партнёров пуст"

        contacts_page.select_kamchatka_region()

        driver.implicitly_wait(3)

        new_region = contacts_page.get_current_region()
        assert "Камчатский" in new_region, f"Регион не изменился: {new_region}"

        new_count = contacts_page.get_partners_count()
        assert new_count != initial_count, "Список партнёров не изменился"

        current_url = driver.current_url
        assert "41-kamchatskij-kraj" in current_url, (
            f"URL не содержит '41-kamchatskij-kraj': {current_url}"
        )

        page_title = driver.title
        assert "Камчатский" in page_title, (
            f"Title не содержит 'Камчатский': {page_title}"
        )
