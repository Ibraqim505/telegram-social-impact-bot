"""
Обработчик отправки теста
"""
import logging
from aiogram import Router
from aiogram.types import Message
from services.file_service import FileService

logger = logging.getLogger(__name__)
router = Router()


@router.message(lambda message: message.text == "✅ Пройти тест на влияние соцсетей")
async def send_test(message: Message):
    """
    Отправляет HTML-файл теста пользователю
    
    Args:
        message: Сообщение от пользователя
    """
    logger.info(f"Пользователь {message.from_user.id} запросил тест")
    
    try:
        # Получаем файл через сервис
        test_file = FileService.get_test_file()
        
        # Информационное сообщение
        info_text = (
            "📝 <b>ТЕСТ НА ВЛИЯНИЕ СОЦИАЛЬНЫХ СЕТЕЙ</b>\n\n"
            
            "Отправляю вам интерактивный HTML-тест.\n\n"
            
            "📋 <b>Инструкция:</b>\n"
            "1️⃣ Скачайте файл <code>social_test.html</code>\n"
            "2️⃣ Откройте его в любом браузере (Chrome, Firefox, Safari и др.)\n"
            "3️⃣ Честно ответьте на все вопросы\n"
            "4️⃣ Нажмите кнопку «Получить результат»\n"
            "5️⃣ Изучите ваш результат и рекомендации\n\n"
            
            "🔒 <b>Конфиденциальность:</b>\n"
            "Все данные обрабатываются локально в вашем браузере. "
            "Никакая информация не отправляется на сервер.\n\n"
            
            "⏱ <b>Время прохождения:</b> 3-5 минут\n\n"
            "📥 Загружаю файл..."
        )
        
        await message.answer(info_text, parse_mode="HTML")
        
        # Отправляем файл
        await message.answer_document(
            document=test_file,
            caption=(
                "✅ Файл теста готов!\n\n"
                "Откройте его в браузере и пройдите тест. "
                "Узнайте, насколько социальные сети влияют на вашу жизнь!"
            )
        )
        
        logger.info(f"Тест успешно отправлен пользователю {message.from_user.id}")
        
    except FileNotFoundError as e:
        logger.error(f"Ошибка при отправке теста: {e}")
        await message.answer(
            "❌ <b>Ошибка!</b>\n\n"
            "К сожалению, файл теста не найден. "
            "Пожалуйста, свяжитесь с администратором.",
            parse_mode="HTML"
        )
    except Exception as e:
        logger.error(f"Непредвиденная ошибка при отправке теста: {e}")
        await message.answer(
            "❌ <b>Произошла ошибка при отправке теста.</b>\n\n"
            "Попробуйте позже или обратитесь к администратору.",
            parse_mode="HTML"
        )
