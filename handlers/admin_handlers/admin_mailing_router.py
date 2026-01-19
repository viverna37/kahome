import asyncio

from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery


from aiogram.utils.keyboard import InlineKeyboardBuilder

from database.repository.main_repository import Repository
from keyboards.ikb import IKB
from states.admin_states.AdminStates import AdminStates

router = Router()


@router.message(F.text == "/admin")
async def admin(message: Message, config):
    if message.from_user.id in config.tg_bot.admin_ids:
        await message.answer("👨‍💻 Админ-панель\nВыберите действие:",
                             reply_markup=IKB.Admin.admin_main_menu())


@router.callback_query(F.data == "admin_back")
async def start_broadcast(callback: CallbackQuery, state: FSMContext, config):
    await state.clear()
    if callback.from_user.id in config.tg_bot.admin_ids:
        await callback.message.edit_text("👨‍💻 Админ-панель\nВыберите действие:",
                             reply_markup=IKB.Admin.admin_main_menu())

@router.callback_query(F.data == "admin_broadcast")
async def start_broadcast(callback: CallbackQuery, state: FSMContext):
    await state.set_state(AdminStates.waiting_for_broadcast_text)
    await callback.message.edit_text("📝 Отправьте текст для рассылки:")


@router.callback_query(F.data == "admin_broadcast_photo")
async def start_broadcast_photo(callback: CallbackQuery, state: FSMContext):
    await state.set_state(AdminStates.waiting_for_broadcast_image)
    await callback.message.edit_text("🖼 Отправьте картинку для рассылки:")


@router.callback_query(F.data == "admin_broadcast_video")
async def start_broadcast_video(callback: CallbackQuery, state: FSMContext):
    await state.set_state(AdminStates.waiting_for_broadcast_video)
    await callback.message.edit_text("🎥 Отправьте видео для рассылки:")

### — MEDIA CAPTURE

@router.message(AdminStates.waiting_for_broadcast_image, F.photo)
async def receive_image(message: Message, state: FSMContext):
    await state.update_data(media_type="photo", file_id=message.photo[-1].file_id)
    await state.set_state(AdminStates.waiting_for_broadcast_media_text)
    await message.answer("✍️ Отправьте подпись к картинке или ❌ для отмены:",
                         reply_markup=InlineKeyboardBuilder().button(text="❌ Отмена", callback_data="admin_back").as_markup())


@router.message(AdminStates.waiting_for_broadcast_video, F.video)
async def receive_video(message: Message, state: FSMContext):
    await state.update_data(media_type="video", file_id=message.video.file_id)
    await state.set_state(AdminStates.waiting_for_broadcast_media_text)
    await message.answer("✍️ Отправьте подпись к видео или ❌ для отмены:",
                         reply_markup=InlineKeyboardBuilder().button(text="❌ Отмена", callback_data="admin_back").as_markup())


### — UNIVERSAL SENDER

@router.message(AdminStates.waiting_for_broadcast_text)
async def process_text_broadcast(message: Message, state: FSMContext, repository: Repository):
    await run_broadcast(message, state, repository, text_only=True)


@router.message(AdminStates.waiting_for_broadcast_media_text)
async def process_media_broadcast(message: Message, state: FSMContext, repository: Repository):
    await run_broadcast(message, state, repository, text_only=False)


### — CORE BROADCAST LOGIC

async def run_broadcast(message: Message, state: FSMContext,repository: Repository, text_only: bool = False):
    if message.text == "❌ Отмена":
        await state.clear()
        await message.answer("❌ Рассылка отменена", reply_markup=IKB.Admin.admin_main_menu())
        return

    data = await state.get_data()
    users = await repository.user_repository.get_users()
    success, failed = 0, 0
    status_message = await message.answer("⏳ Начинаем рассылку...")

    for user in users:
        try:
            if text_only:
                await message.bot.send_message(user.user_id, message.text, reply_markup=IKB.User.main_menu())
            else:
                media_type = data.get("media_type")
                file_id = data.get("file_id")
                if media_type == "photo":
                    await message.bot.send_photo(user.user_id, photo=file_id, caption=message.text, reply_markup=IKB.User.main_menu())
                elif media_type == "video":
                    await message.bot.send_video(user.user_id, video=file_id, caption=message.text, reply_markup=IKB.User.main_menu())
            success += 1
        except Exception as e:
            failed += 1

        if (success + failed) % 5 == 0:
            await status_message.edit_text(
                f"✉️ Отправлено: {success}\n❌ Ошибок: {failed}"
            )
        await asyncio.sleep(0.07)

    await status_message.edit_text(
        f"✅ Рассылка завершена!\n\n📊 Статистика:\n✓ Успешно: {success}\n❌ Ошибок: {failed}\n📱 Всего пользователей: {len(users)}"
    )

    await state.clear()
    await message.answer("👨‍💻 Админ-панель\nВыберите действие:", reply_markup=IKB.Admin.admin_main_menu())


