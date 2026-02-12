from aiogram.fsm.state import State, StatesGroup


class MenuState(StatesGroup):
    """Состояния FSM для сценария формирования списка покупок."""

    waiting_files = State()
    waiting_people = State()
