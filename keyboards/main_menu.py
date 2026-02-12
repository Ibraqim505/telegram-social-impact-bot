"""
Модуль клавиатур бота
"""
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def get_main_keyboard() -> ReplyKeyboardMarkup:
    """
    Создает главную клавиатуру меню бота
    
    Returns:
        ReplyKeyboardMarkup: Клавиатура с кнопками меню
    """
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📚 Теория")],
            [KeyboardButton(text="✅ Пройти тест на влияние соцсетей")],
            [KeyboardButton(text="ℹ️ О проекте")]
        ],
        resize_keyboard=True,
        input_field_placeholder="Выберите действие..."
    )
    return keyboard
