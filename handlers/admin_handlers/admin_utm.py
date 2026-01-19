from aiogram import F, Router
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message, BufferedInputFile

from database.repository.main_repository import Repository
from keyboards.ikb import IKB

import qrcode
import io
router = Router()

@router.callback_query(F.data == "add_utm")
async def add_utm(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text("Введи название новой метки", reply_markup=IKB.Admin.admin_cancel())
    await state.set_state("wait_name_utm")

@router.message(StateFilter("wait_name_utm"))
async def wait_name_utm(message: Message, state: FSMContext, repository: Repository):
    record_id = await repository.utm_repository.create_utm(message.text)

    utm_param = f"utm_{record_id.id}"
    link = f"https://t.me/Kahome_samara_bot?start={utm_param}"

    # Генерация QR
    qr_img = qrcode.make(link)
    buf = io.BytesIO()
    qr_img.save(buf, format='PNG')
    buf.seek(0)

    qr_bytes = buf.getvalue()
    file = BufferedInputFile(qr_bytes, filename="qr.png")

    await message.answer_photo(file,
                               caption=f"Вот ваша метка:\n\nНазвание: {message.text}\nID: {record_id.id}\nСсылка: {link}")

    await message.answer("👨‍💻 Админ-панель\nВыберите действие:",
                                         reply_markup= IKB.Admin.admin_main_menu())
    await state.clear()

@router.callback_query(F.data == "statistics_utm")
async def statistics_utm(callback: CallbackQuery, repository: Repository):
    data = await repository.utm_repository.get_utms()
    mess = ""
    for i in enumerate(data):
        mess += f"{i[0]}. {i[1].name} --- {i[1].statistics}\n"
    await callback.message.edit_text(f"Статистика по меткам\n{mess}\n\nДля яяяя метки тыкни кнопку с номером", reply_markup= IKB.Admin.utm_delete_keyboard(data))

@router.callback_query(F.data.startswith("utm_delete_"))
async def add_utm(callback: CallbackQuery, repository: Repository):
    utm_id = callback.data.split("_")[-1]
    print(utm_id)
    await repository.utm_repository.delete_utm(utm_id)
    await statistics_utm(callback, repository)
