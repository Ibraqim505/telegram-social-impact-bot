"""
Обработчик команды /start и информации о проекте
"""
import logging
from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from keyboards.main_menu import get_main_keyboard

logger = logging.getLogger(__name__)
router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    """
    Обработчик команды /start
    
    Args:
        message: Сообщение от пользователя
    """
    logger.info(f"Пользователь {message.from_user.id} запустил бота")
    
    welcome_text = (
        f"👋 <b>Добро пожаловать, {message.from_user.first_name}!</b>\n\n"
        
        "🎓 <b>Образовательный проект по информатике</b>\n"
        "📱 <b>Тема:</b> «Социальные сети и их влияние на общество и поведение человека»\n\n"
        
        "🔍 <b>Что вы можете сделать:</b>\n"
        "• Изучить теоретический материал о социальных сетях\n"
        "• Узнать о психологическом влиянии соцсетей\n"
        "• Пройти интерактивный тест на зависимость\n\n"
        
        "👇 <b>Выберите действие в меню ниже</b>"
    )
    
    await message.answer(
        welcome_text,
        reply_markup=get_main_keyboard(),
        parse_mode="HTML"
    )


@router.message(lambda message: message.text == "ℹ️ О проекте")
async def about_project(message: Message):
    """
    Обработчик кнопки "О проекте"
    
    Args:
        message: Сообщение от пользователя
    """
    logger.info(f"Пользователь {message.from_user.id} запросил информацию о проекте")
    
    about_text = (
        "📋 <b>О ПРОЕКТЕ</b>\n\n"
        
        "🎯 <b>Цель:</b>\n"
        "Предоставить образовательный материал о влиянии социальных сетей "
        "на современное общество и помочь пользователям оценить свою зависимость от соцсетей.\n\n"
        
        "🔬 <b>Актуальность:</b>\n"
        "В современном мире социальные сети играют огромную роль в жизни людей. "
        "Важно понимать как позитивные, так и негативные аспекты их влияния.\n\n"
        
        "📚 <b>Разделы:</b>\n"
        "• <b>Теория</b> — научно обоснованная информация о социальных сетях\n"
        "• <b>Тест</b> — интерактивная диагностика влияния соцсетей на вашу жизнь\n\n"
        
        "👨‍💻 <b>Технологии:</b>\n"
        "Python, Aiogram 3.x, HTML/CSS/JavaScript\n\n"
        
        "💡 Проект создан в образовательных целях"
    )
    
    await message.answer(about_text, parse_mode="HTML")
