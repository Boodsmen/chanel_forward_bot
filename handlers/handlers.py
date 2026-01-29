from aiogram import Router, F, Bot
from aiogram.types import Message, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.filters import CommandStart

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
    await message.answer("👋 Привет, шеф! Перешли мне сообщение, и я опубликую его в канал без лишних подписей.")

@router.message(F.text)
async def handle_text(message: Message, bot: Bot):
    """Обработка чистого текста"""
    try:
        await bot.send_message(
            chat_id=CHANNEL_ID,
            text=message.text, # Берем только текст, метаданные пересылки теряются
            reply_markup=get_buy_keyboard()
        )
        await message.answer("✅ Текст опубликован!")
    except Exception as e:
        await message.answer(f"❌ Ошибка: {e}")

@router.message(F.photo)
async def handle_photo(message: Message, bot: Bot):
    """Обработка фото (берем самое большое качество)"""
    try:
        await bot.send_photo(
            chat_id=CHANNEL_ID,
            photo=message.photo[-1].file_id,
            caption=message.caption, # Если есть подпись
            reply_markup=get_buy_keyboard()
        )
        await message.answer("✅ Фото опубликовано!")
    except Exception as e:
        await message.answer(f"❌ Ошибка: {e}")

@router.message(F.video)
async def handle_video(message: Message, bot: Bot):
    """Обработка видео"""
    try:
        await bot.send_video(
            chat_id=CHANNEL_ID,
            video=message.video.file_id,
            caption=message.caption,
            reply_markup=get_buy_keyboard()
        )
        await message.answer("✅ Видео опубликовано!")
    except Exception as e:
        await message.answer(f"❌ Ошибка: {e}")