from aiogram import Router, F, Bot
from aiogram.types import Message, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.filters import CommandStart

# Импортируем настройки
from handlers.config import ADMIN_ID, CHANNEL_ID, OWNER_USERNAME

router = Router()

# Фильтр: бот реагирует ТОЛЬКО на сообщения от Владельца
router.message.filter(F.from_user.id == ADMIN_ID)

def get_buy_keyboard():
    """Создает кнопку со ссылкой на ЛС владельца"""
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(
        text="Приобрести", 
        url=f"https://t.me/{OWNER_USERNAME}"
    ))
    return builder.as_markup()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("👋 Привет, шеф! Просто перешли сообщение, и я скопирую его в канал с сохранением жирного шрифта и ссылок.")

@router.message()
async def handle_any_content(message: Message, bot: Bot):
    """
    Универсальный обработчик. 
    Метод copy_message сам понимает, текст это, фото или видео,
    и сохраняет всё форматирование (жирный текст, ссылки и т.д.).
    """
    try:
        await bot.copy_message(
            chat_id=CHANNEL_ID,
            from_chat_id=message.chat.id,
            message_id=message.message_id,
            reply_markup=get_buy_keyboard()
        )
        await message.answer("✅ Опубликовано (форматирование сохранено)!")
    except Exception as e:
        await message.answer(f"❌ Ошибка: {e}")