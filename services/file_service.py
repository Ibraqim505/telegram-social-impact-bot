"""
Сервис для работы с файлами
"""
import os
import logging
from aiogram.types import FSInputFile

logger = logging.getLogger(__name__)


class FileService:
    """Класс для работы с файлами бота"""
    
    @staticmethod
    def get_test_file() -> FSInputFile:
        """
        Получает HTML-файл теста
        
        Returns:
            FSInputFile: Файл для отправки пользователю
            
        Raises:
            FileNotFoundError: Если файл не найден
        """
        file_path = os.path.join('static', 'social_test.html')
        
        if not os.path.exists(file_path):
            logger.error(f"Файл не найден: {file_path}")
            raise FileNotFoundError(f"Файл теста не найден: {file_path}")
        
        logger.info(f"Отправка файла: {file_path}")
        return FSInputFile(file_path, filename="social_test.html")
