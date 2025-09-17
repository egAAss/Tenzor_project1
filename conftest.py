"""
Фикстура драйвера с настройкой папки загрузок.
"""

import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


@pytest.fixture(scope="function")
def driver():
    """
    Фикстура для инициализации WebDriver.
    Игнорирует точную версию Chrome и использует последнюю доступную версию chromedriver.
    Копирует драйвер в C:\WebDriver\chromedriver.exe — путь без кириллицы.
    """
    download_dir = os.path.dirname(os.path.abspath(__file__))

    """
        Использовал свой вебдрайвер, скачанный заранее - версия "140.0.7339.82", т.к. на моем ПК стоит "140.0.7339.128", Canary
    """
    # Папка для драйвера — путь с латиницей
    driver_folder = r"C:\WebDriver"
    chromedriver_path = os.path.join(driver_folder, "chromedriver.exe")
    download_dir = r"C:\Users\Макар\PycharmProjects\tenzor_project\tests"

    os.makedirs(driver_folder, exist_ok=True)

    chrome_options = Options()
    # chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")

    prefs = {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "safebrowsing.enabled": True,
        "plugins.always_open_pdf_externally": True,
    }
    chrome_options.add_experimental_option("prefs", prefs)

    service = Service(executable_path=chromedriver_path)

    driver = webdriver.Chrome(service=service, options=chrome_options)

    driver.implicitly_wait(10)
    yield driver
    driver.quit()
