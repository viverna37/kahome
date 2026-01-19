import math
from typing import Any

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


class IKB:
    class Admin:
        @staticmethod
        def admin_main_menu():
            builder = InlineKeyboardBuilder()
            builder.row(
                InlineKeyboardButton(
                    text="📝 Рассылка", callback_data="admin_broadcast"),
                InlineKeyboardButton(
                    text="🖼 Рассылка с картинкой", callback_data="admin_broadcast_photo"
                ),
                InlineKeyboardButton(text="➕ Добавить метку", callback_data="add_utm"),
                InlineKeyboardButton(text="📊 Статистика по меткам", callback_data="statistics_utm"),
                InlineKeyboardButton(text="🫂 Пользователи", callback_data="count_people"),

            )
            builder.adjust(1)
            return builder.as_markup()

        @staticmethod
        def admin_cancel():
            builder = InlineKeyboardBuilder()
            builder.row(InlineKeyboardButton(text="❌ Отмена", callback_data="admin_back"))
            builder.adjust(1)
            return builder.as_markup()

        @staticmethod
        def utm_delete_keyboard(data):
            builder = InlineKeyboardBuilder()
            for i in enumerate(data):
                builder.row(
                    InlineKeyboardButton(
                        text=f"{i[0]}", callback_data=f"utm_delete_{i[1].id}")
                )
            builder.adjust(6)
            builder.row(
                InlineKeyboardButton(
                    text="❌ Выйти", callback_data="admin_back"))
            return builder.as_markup()


    class User:
        @staticmethod
        def main_menu() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="ℹ️ О нас", callback_data="about")
            # builder.button(text="🏠 Каталог квартир", callback_data="catalog")
            builder.button(text="🏡 Бронируй без комиссий 👍", url="https://homereserve.ru/MEAV8FkigN?apartments=256619,267867,248095,61023,328483,156907,93816,111449,253955,124819,74813,70124,86827,269328,52643,98651,114184,241316,213390,173885,152809,146619,164484,181985,129465,174882,311076,64850,241025")
            builder.button(text="❓ Как забронировать?", callback_data="how_to_book")
            builder.button(text="📋 Правила аренды", callback_data="rules")
            # builder.button(text="💬 Поддержка", callback_data="support")
            builder.button(text="💬 Поддержка", url="https://t.me/KA_HOME24")
            builder.button(text="🎁 Бонусы для гостей", url="https://bonys-ka-home.aqulas.me")
            builder.adjust(1, 1, 2, 1, 1)

            return builder.as_markup()

        @staticmethod
        def back() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="Назад ❌", callback_data="back")
            builder.adjust(1)

            return builder.as_markup()

        @staticmethod
        def apartment_keyboard(apartment_data, page=0, ITEMS_PER_PAGE = 7, flag=None) -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()

            total_pages = math.ceil(len(apartment_data) / ITEMS_PER_PAGE)
            start = page * ITEMS_PER_PAGE
            end = start + ITEMS_PER_PAGE
            page_items = apartment_data[start:end]

            # отдельные кнопки для объектов
            for apartment in page_items:
                builder.row(
                    InlineKeyboardButton(
                        text=f"ап-ты {apartment.title}",
                        callback_data=f"apartment_{apartment.id}"
                    )
                )

            # кнопки навигации в одной строке
            nav_buttons = []
            if page > 0:
                nav_buttons.append(InlineKeyboardButton(text="◀️ Назад", callback_data=f"page_{page - 1}"))
            nav_buttons.append(InlineKeyboardButton(text=f"{page + 1}/{total_pages}", callback_data="noop"))
            if page < total_pages - 1:
                nav_buttons.append(InlineKeyboardButton(text="Вперёд ▶️", callback_data=f"page_{page + 1}"))

            builder.row(*nav_buttons)

            # кнопка "Назад" отдельной строкой
            builder.row(InlineKeyboardButton(text="Назад ❌", callback_data="back"))
            builder.row(InlineKeyboardButton(text="Фильтры 📌", callback_data="filter"))
            if flag:
                builder.row(InlineKeyboardButton(text="Очистить фильтр 🔄️", callback_data="clear_filter"))

            return builder.as_markup()

        @staticmethod
        def district_keyboard(apartment_data) -> InlineKeyboardMarkup:
            districts = list({a.district for a in apartment_data if a.district})

            builder = InlineKeyboardBuilder()
            for d in districts:
                builder.button(text=d, callback_data=f"district_{d}")
            builder.adjust(2)
            builder.row(InlineKeyboardButton(text="Назад ❌", callback_data="back"))
            return builder.as_markup()

        @staticmethod
        def guests_keyboard(apartment_data, district) -> InlineKeyboardMarkup:
            guests_set = sorted({a.guests for a in apartment_data if a.guests})

            builder = InlineKeyboardBuilder()
            for g in guests_set:
                builder.button(text=str(g), callback_data=f"guests_{g}")
            builder.adjust(3)
            builder.row(InlineKeyboardButton(text="Назад ❌", callback_data="back"))
            return builder.as_markup()

        @staticmethod
        def rooms_keyboard(apartment_data, district, guests) -> InlineKeyboardMarkup:
            rooms_set = sorted({a.rooms for a in apartment_data if a.rooms})

            builder = InlineKeyboardBuilder()
            for r in rooms_set:
                builder.button(text=str(r), callback_data=f"rooms_{r}")
            builder.adjust(3)
            builder.row(InlineKeyboardButton(text="Назад ❌", callback_data="back"))
            return builder.as_markup()

        @staticmethod
        def photo_keyboard(photos, page: int, url_avito: str, url_realty: str) -> InlineKeyboardMarkup:
            total_pages = len(photos)
            builder = InlineKeyboardBuilder()

            nav_buttons = []
            if page > 0:
                nav_buttons.append(InlineKeyboardButton(text="◀️", callback_data=f"photo_{page - 1}"))
            nav_buttons.append(InlineKeyboardButton(text=f"{page + 1}/{total_pages}", callback_data="noop"))
            if page < total_pages - 1:
                nav_buttons.append(InlineKeyboardButton(text="▶️", callback_data=f"photo_{page + 1}"))

            builder.row(*nav_buttons)
            builder.row(InlineKeyboardButton(text="🔒 Забронировать Авито", url=url_avito))
            builder.row(InlineKeyboardButton(text="🔒 Забронировать Рилти", url=url_realty))
            builder.row(InlineKeyboardButton(text="🔙 Назад в каталог", callback_data="catalog"))

            return builder.as_markup()





