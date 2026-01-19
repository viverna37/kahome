from aiogram.types import ReplyKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder

from static.button_texts import ButtonTexts

class RKB:
    class MainMenu:
        @staticmethod
        async def get_main_menu_keyboard() -> ReplyKeyboardMarkup:
            """Главное меню клиента"""
            builder = ReplyKeyboardBuilder()

            builder.button(text=ButtonTexts.MainMenu.main_menu[0])
            builder.button(text=ButtonTexts.MainMenu.main_menu[1])
            builder.button(text=ButtonTexts.MainMenu.main_menu[2])
            builder.button(text=ButtonTexts.MainMenu.main_menu[3])
            builder.button(text=ButtonTexts.MainMenu.main_menu[4])
            builder.button(text=ButtonTexts.MainMenu.main_menu[5])


            # Оптимальное расположение
            builder.adjust(2, 1, 1, 2)

            return builder.as_markup(
                resize_keyboard=True,
                input_field_placeholder="Выберите действие"
            )
    class CancelKeyboard:
        @staticmethod
        async def get_cancel_keyboard() -> ReplyKeyboardMarkup:

            builder = ReplyKeyboardBuilder()
            builder.button(text="Отменить")

            return builder.as_markup(
                resize_keyboard=True
            )