from aiogram.fsm.state import StatesGroup, State


class ApartmentFilter(StatesGroup):
    district = State()
    guests = State()
    rooms = State()
    price = State()