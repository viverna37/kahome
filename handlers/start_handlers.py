from aiogram import F, Router
from aiogram.types import Message, CallbackQuery

from database.models import *
from database.repository.main_repository import Repository
from keyboards.ikb import IKB

router = Router()

@router.message(F.text.startswith("/start"))
async def start_handler(message: Message, repository: Repository):
    user = await repository.user_repository.get_user_by_telegram_id(message.from_user.id)
    payload = message.text.split(maxsplit=1)[1] if len(message.text.split()) > 1 else None
    if not user:
        await repository.user_repository.create_user(
            full_name=message.from_user.full_name,
        telegram_id=message.from_user.id,
            username=message.from_user.username,
        )
        if payload and payload.startswith("utm_"):
            try:
                utm_id = payload.split("_")[1]
                utm_data = await repository.utm_repository.get_utm_by_id(utm_id)
                await repository.utm_repository.update_statistics_by_id(utm_data.id)
            except (IndexError, ValueError):
                pass
    await message.answer("""Здравствуй ! 🫶

Я — бот KAhome, и я сделаю твою  аренду простой и выгодной!

✨ Я  помогу тебе 
• Найти и забронировать уютную квартиру  🏠
• По выгодной цене — БЕЗ КОМИССИИ площадок бронирования ! 💰
• Сэкономлю  тебе время и нервы ✅

Хочешь подобрать жилье? Начнем! 😊""", reply_markup=IKB.User.main_menu())

@router.callback_query(F.data == "back")
async def back_handler(callback_query: CallbackQuery):
    try:
        await callback_query.message.edit_text("""Здравствуй ! 🫶

Я — бот KAhome, и я сделаю твою  аренду простой и выгодной!

✨ Я  помогу тебе 
• Найти и забронировать уютную квартиру  🏠
• По выгодной цене — БЕЗ КОМИССИИ площадок бронирования ! 💰
• Сэкономлю  тебе время и нервы ✅

Хочешь подобрать жилье? Начнем! 😊""", reply_markup=IKB.User.main_menu())
    except:
        await callback_query.message.delete()
        await callback_query.message.answer("""Здравствуй ! 🫶

Я — бот KAhome, и я сделаю твою  аренду простой и выгодной!

✨ Я  помогу тебе 
• Найти и забронировать уютную квартиру  🏠
• По выгодной цене — БЕЗ КОМИССИИ площадок бронирования ! 💰
• Сэкономлю  тебе время и нервы ✅

Хочешь подобрать жилье? Начнем! 😊""", reply_markup=IKB.User.main_menu())
