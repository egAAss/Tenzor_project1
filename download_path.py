"""
Возвращает путь к директории с тестами для загрузки файлов.
"""

import os


def get_download_path():
    """Возвращает абсолютный путь к папке с тестами."""
    return os.path.dirname(os.path.abspath(__file__))