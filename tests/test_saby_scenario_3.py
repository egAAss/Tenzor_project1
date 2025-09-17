"""
Тест третьего сценария: загрузка и проверка размера плагина.
"""

import os
import time
from pages.saby_main_page import SabyMainPage
from pages.saby_download_page import SabyDownloadPage
from download_path import get_download_path


class TestSabyScenario3:
    """Третий сценарий: загрузка Saby(десктоп)."""

    PLUGIN_FILENAME = "saby-setup.exe"

    def wait_for_download(self, timeout=30):
        """Ждёт загрузки файла."""
        download_dir = r"C:\Users\Макар\PycharmProjects\tenzor_project\tests"
        file_path = os.path.join(download_dir, self.PLUGIN_FILENAME)

        start_time = time.time()
        while time.time() - start_time < timeout:
            if os.path.exists(file_path) and os.path.getsize(file_path) > 0:
                file_size = os.path.getsize(file_path)
                return file_path
            time.sleep(1)

        raise TimeoutError(f"Файл {self.PLUGIN_FILENAME} не был загружен за {timeout} сек")

    def test_download_and_verify_plugin_size(self, driver):
        """Выполняет все шаги третьего сценария."""

        driver.get("https://saby.ru")
        saby_main = SabyMainPage(driver)
        saby_main.go_to_download_page()

        download_page = SabyDownloadPage(driver)
        download_page.switch_to_plugin_tab()

        expected_size_mb = download_page.get_expected_file_size_mb()

        download_dir = os.path.dirname(os.path.abspath(__file__))
        before_files = set(os.listdir(download_dir))

        download_page.click_download_plugin()

        downloaded_file_path = self.wait_for_download()
        assert os.path.exists(downloaded_file_path), "Файл не загружен"

        file_size_bytes = os.path.getsize(downloaded_file_path)
        file_size_mb = file_size_bytes / (1024 * 1024)

        tolerance = 0.1
        assert abs(file_size_mb - expected_size_mb) <= tolerance, (
            f"Размер не совпадает. Ожидалось: {expected_size_mb} МБ, "
            f"фактически: {file_size_mb:.2f} МБ"
        )