# from aiogram import Router, F
# from aiogram.fsm.context import FSMContext
# from aiogram.types import CallbackQuery, Message, InputMediaPhoto
#
# from database.models import ApartmentPhotos, Apartment
# from keyboards.ikb import IKB
# from states.user_states.filter_state import ApartmentFilter
#
# router = Router()
#
#
# @router.callback_query(F.data == "catalog")
# async def back_to_catalog(callback_query: CallbackQuery, state: FSMContext, db: DataBase):
#     data = await state.get_data()
#     apartments = data.get("filtered_apartments")
#
#     if apartments:
#         # есть фильтрованные квартиры
#         flag = True
#     else:
#         # фильтры не применялись — показываем все квартиры
#         apartments = await db.get_from_db(Apartment)
#         flag = False
#
#     # обнуляем страницу
#     await state.update_data(page=0)
#
#     # строим клавиатуру с нужным флагом
#     markup = IKB.User.apartment_keyboard(apartments, 0, flag=flag)
#
#     try:
#         await callback_query.message.edit_text("Вот наш каталог", reply_markup=markup)
#     except:
#         # если сообщение не редактируется
#         await callback_query.message.delete()
#         await callback_query.message.answer("Вот наш каталог", reply_markup=markup)
#
#     await callback_query.answer()
#
#
# @router.callback_query(F.data.startswith("page_"))
# async def change_page_filtered(callback_query: CallbackQuery, state: FSMContext, db: DataBase):
#     page = int(callback_query.data.split("_")[1])
#     data = await state.get_data()
#     print(data)
#     apartments = data.get("filtered_apartments", [])
#
#     if not apartments:
#         apartments = await db.get_from_db(Apartment)
#
#     # обновляем страницу в state
#     await state.update_data(page=page)
#
#     # формируем клавиатуру
#     markup = IKB.User.apartment_keyboard(apartments, page)
#
#     # правильно редактируем клавиатуру у сообщения в чате
#     await callback_query.message.edit_reply_markup(reply_markup=markup)
#
#     await callback_query.answer()
#
#
# async def show_apartment_photo(callback_query: CallbackQuery, state: FSMContext, db: DataBase):
#     data = await state.get_data()
#     photos = data.get("apartment_photos", [])
#     page = data.get("photo_page", 0)
#     apartment_id = data.get("current_apartment_id")
#
#     if not photos:
#         await callback_query.answer("Фото не найдено", show_alert=True)
#         return
#
#     # Получаем текст для подписи из таблицы Apartment
#     apartment = (await db.get_from_db(Apartment, filters={"id": apartment_id}))[0]
#     # caption = apartment.description if hasattr(apartment, "description") else ""
#     caption = (f"<b><i>Апартаменты {apartment.title}</i></b>\n\n"
#                f"<b>Удобства:</b>\n"
#                f"{apartment.conveniences}\n\n"
#                f"<b>Расстояния:</b>\n"
#                f"{apartment.distance}\n\n"
#                f"<b>Район:</b> {apartment.district}\n"
#                f"<b>Цена за сутки:</b> {apartment.price_per_day}\n"
#                f"<b>Комнаты:</b> {apartment.rooms}\n"
#                f"<b>Гости:</b> {apartment.guests}\n"
#                f"<b>Адрес:</b> {apartment.address}")
#
#     markup = IKB.User.photo_keyboard(photos, page, apartment.url_avito, apartment.url_realty)
#     media = InputMediaPhoto(media=photos[page], caption=caption if page == 0 else None)
#     # подпись показываем только на первом фото, остальные без подписи
#
#     await callback_query.message.edit_media(media=media, reply_markup=markup)
#     await callback_query.answer()
#
#
# @router.callback_query(F.data.startswith("apartment_"))
# async def view_apartment(callback_query: CallbackQuery, db: DataBase, state: FSMContext):
#     apartment_id = int(callback_query.data.split("_")[1])
#
#     # получаем все фото для квартиры
#     photos = await db.get_from_db(ApartmentPhotos, filters={"apartment_id": apartment_id})
#
#     if not photos:
#         await callback_query.answer("Фото не найдены", show_alert=True)
#         return
#
#     # сохраняем в state для пагинации
#     await state.update_data(
#         apartment_photos=[p.file_id for p in photos],
#         photo_page=0,
#         current_apartment_id=apartment_id
#     )
#
#     # показываем первое фото с подписью
#     await show_apartment_photo(callback_query, state, db)
#
#
# @router.callback_query(F.data.startswith("photo_"))
# async def change_photo(callback_query: CallbackQuery, state: FSMContext, db: DataBase):
#     page = int(callback_query.data.split("_")[1])
#     await state.update_data(photo_page=page)
#     await show_apartment_photo(callback_query, state, db)
#
#
# @router.callback_query(F.data == "filter")
# async def start_filter(callback_query: CallbackQuery, state: FSMContext, db: DataBase):
#     apartment_data = await db.get_from_db(Apartment)
#     await callback_query.message.edit_text("Выберите район:", reply_markup=IKB.User.district_keyboard(apartment_data))
#     await  state.set_state(ApartmentFilter.district)
#
# @router.callback_query(F.data == "clear_filter")
# async def start_filter(callback_query: CallbackQuery, state: FSMContext, db: DataBase):
#     await state.clear()
#     apartments = await db.get_from_db(Apartment)
#     markup = IKB.User.apartment_keyboard(apartments, 0, flag=False)
#     await callback_query.message.edit_text("Вот наш каталог", reply_markup=markup)
#
# # выбор района
# @router.callback_query(F.data.startswith("district_"), ApartmentFilter.district)
# async def select_district(callback_query: CallbackQuery, state: FSMContext, db: DataBase):
#     district = callback_query.data.split("_", 1)[1]
#     await state.update_data(district=district)
#
#     apartment_data = await db.get_from_db(Apartment)
#     await callback_query.message.edit_text(f"Выбран район: {district}\nСколько гостей?",
#                                            reply_markup=IKB.User.guests_keyboard(apartment_data=apartment_data,
#                                                                                  district=district))
#     await  state.set_state(ApartmentFilter.guests)
#
#
# # выбор гостей
# @router.callback_query(F.data.startswith("guests_"), ApartmentFilter.guests)
# async def select_guests(callback_query: CallbackQuery, state: FSMContext, db: DataBase):
#     guests = int(callback_query.data.split("_")[1])
#     await state.update_data(guests=guests)
#
#     data = await state.get_data()
#     district = data["district"]
#     apartment_data = await db.get_from_db(Apartment)
#     await callback_query.message.edit_text(f"Выбрано гостей: {guests}\nСколько комнат?",
#                                            reply_markup=IKB.User.rooms_keyboard(apartment_data=apartment_data,
#                                                                                 district=district, guests=guests))
#     await  state.set_state(ApartmentFilter.rooms)
#
#
# # выбор комнат
# @router.callback_query(F.data.startswith("rooms_"), ApartmentFilter.rooms)
# async def select_rooms(callback_query: CallbackQuery, state: FSMContext, db: DataBase):
#     rooms = int(callback_query.data.split("_")[1])
#     await state.update_data(rooms=rooms)
#
#     await callback_query.message.edit_text("Введите максимальную цену за сутки:")
#     await  state.set_state(ApartmentFilter.price)
#
#
# async def show_apartments(message: Message | CallbackQuery, state: FSMContext):
#     """
#     Показывает список квартир пользователю с пагинацией.
#     message — это либо Message (при первом показе), либо CallbackQuery (при перелистывании страниц)
#     """
#     data = await state.get_data()
#     apartments = data.get("filtered_apartments", [])
#     page = data.get("page", 0)
#
#     if not apartments:
#         text = "По вашим параметрам ничего не найдено 😔"
#         if isinstance(message, CallbackQuery):
#             await message.message.edit_text(text)
#             await message.answer()
#         else:
#             await message.answer(text)
#         return
#
#     # строим клавиатуру с пагинацией
#     markup = IKB.User.apartment_keyboard(apartment_data=apartments, page=page, flag=True)
#
#     text = "Вот что мы нашли для вас:"
#     if isinstance(message, CallbackQuery):
#         # редактируем существующее сообщение (листы страниц)
#         await message.message.edit_text(text, reply_markup=markup)
#         await message.answer()  # чтобы убрать «часики» на кнопке
#     else:
#         # первое сообщение пользователю
#         await message.answer(text, reply_markup=markup)
#
#
# @router.message(ApartmentFilter.price)
# async def select_price(message: Message, state: FSMContext, db: DataBase):
#     data = await state.get_data()
#     district = data["district"]
#     min_guests = data["guests"]
#     min_rooms = data["rooms"]
#     max_price = float(message.text)
#
#     # получаем квартиры только по району
#     apartments = await db.get_from_db(
#         Apartment,
#         filters={"district": district}  # остальные фильтры проверим вручную
#     )
#
#     # фильтруем квартиры по минимальным гостям, комнатам и максимальной цене
#     filtered = [
#         a for a in apartments
#         if a.guests >= min_guests
#            and a.rooms >= min_rooms
#            and a.price_per_day <= max_price
#     ]
#
#     # сохраняем отфильтрованный список в state и обнуляем страницу
#     await state.update_data(filtered_apartments=filtered, page=0)
#
#     # показываем результат пользователю
#     await show_apartments(message, state)
