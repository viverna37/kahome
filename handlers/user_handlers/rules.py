from aiogram import Router, F
from aiogram.types import CallbackQuery, Message

from database.models import ApartmentPhotos
from keyboards.ikb import IKB

router = Router()

@router.callback_query(F.data == "rules")
async def back_handler(callback_query: CallbackQuery):
    await callback_query.message.edit_text("""🏠 Правила проживания

🚫 Запрещено:
• Проведение шумных мероприятий и распитие алкоголя 🎉🍻
• Хождение в уличной обуви по квартире 👞🚫
• Курение (сигареты, вейпы, кальяны) — штраф 5 000 ₽ 🚭
• Проживание с животными 🐶🐱🚫

🔇 Режим тишины:
• с 22:00 до 9:00 🌙
• с 13:00 до 15:00 😴

👥 Возрастные ограничения:
• Основной возраст гостей — от 22 лет 👨‍💼
• Лица младше 18 лет — только в сопровождении родителей 👨‍👦

✨ Просим бережно относиться к жилью и соблюдать правила — это помогает сохранять комфорт для всех гостей!""", reply_markup=IKB.User.back())