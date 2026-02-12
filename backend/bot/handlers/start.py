import json
import logging

from aiogram import F, Router
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
    WebAppInfo,
)
from aiogram.utils.keyboard import InlineKeyboardBuilder

from bot.states import MenuState
from utils.redis_stub import redis_stub

logger = logging.getLogger(__name__)
router = Router(name="menu")


def _get_people_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="1", callback_data="people:1"),
        InlineKeyboardButton(text="2", callback_data="people:2"),
        InlineKeyboardButton(text="3", callback_data="people:3"),
        InlineKeyboardButton(text="4+", callback_data="people:4"),
    )
    return builder.as_markup()


@router.message(Command("start"))
async def cmd_start(message: Message, state: FSMContext) -> None:
    """Приветствие и вопрос «на сколько человек»; переход в waiting_files."""
    await state.clear()
    await state.set_state(MenuState.waiting_files)
    await state.set_data({})
    await message.answer(
        "Привет! Отправь мне меню на неделю и файлы с рецептами — я составлю список покупок.\n\n"
        "На сколько человек готовим? (введите число или нажмите кнопку)",
        reply_markup=_get_people_keyboard(),
    )


@router.callback_query(F.data.startswith("people:"), StateFilter(MenuState.waiting_files))
async def on_people_callback(callback: CallbackQuery, state: FSMContext) -> None:
    """Обработка выбора количества человек из инлайн-кнопок."""
    try:
        num = int(callback.data.split(":")[1])
        people = max(1, min(num, 20))
    except (ValueError, IndexError):
        people = 2
    data = await state.get_data()
    if data.get("people_count") is None:
        await state.update_data(people_count=people)
        await callback.message.edit_text(
            f"Принято: {people} чел. Теперь отправьте меню и рецепты (документы или фото)."
        )
    await callback.answer()


@router.message(StateFilter(MenuState.waiting_files), F.text)
async def on_people_text(message: Message, state: FSMContext) -> None:
    """В состоянии waiting_files первое текстовое сообщение — количество человек."""
    data = await state.get_data()
    if data.get("people_count") is not None:
        return  # уже задано — текст не обрабатываем как число (файлы ждём)
    try:
        people = int(message.text.strip())
        people = max(1, min(people, 20))
    except ValueError:
        await message.answer("Введите число от 1 до 20 или нажмите кнопку.")
        return
    await state.update_data(people_count=people)
    await message.answer(
        f"Принято: {people} чел. Теперь отправьте меню и рецепты (документы или фото)."
    )


async def _stub_analyze(files: list[dict], people_count: int) -> str:
    """Заглушка анализа: не вызываем реальные API."""
    return f"Список на 3 дней, {people_count} чел."


def _keyboard_ready() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(
            text="Готово, анализировать",
            callback_data="menu:ready",
        )
    )
    return builder.as_markup()


def _keyboard_open_list(web_app_url: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(
            text="Открыть список",
            web_app=WebAppInfo(url="https://efef505687829754-178-159-28-107.serveousercontent.com"),
        )
    )
    return builder.as_markup()


@router.message(StateFilter(MenuState.waiting_files), F.photo)
async def on_photo(message: Message, state: FSMContext) -> None:
    """Приём фото в состоянии waiting_files."""
    data = await state.get_data()
    if data.get("people_count") is None:
        await message.answer("Сначала укажите, на сколько человек готовим (число или кнопка).")
        return
    files: list[dict] = data.get("files") or []
    # Берём самое большое фото (последнее в списке)
    photo = message.photo[-1]
    files.append({"name": f"photo_{photo.file_unique_id}.jpg", "file_id": photo.file_id})
    await state.update_data(files=files)
    # Заглушка Redis: передаём объект с данными
    key = f"menu:{message.from_user.id}:{message.chat.id}"
    await redis_stub.set(key, json.dumps({"people_count": data.get("people_count"), "files": files}, ensure_ascii=False))
    count = len(files)
    await message.answer(
        f"Принято. Файлов: {count}. Отправьте ещё или нажмите «Готово, анализировать».",
        reply_markup=_keyboard_ready(),
    )


@router.message(StateFilter(MenuState.waiting_files), F.document)
async def on_document(message: Message, state: FSMContext) -> None:
    """Приём документов в состоянии waiting_files."""
    data = await state.get_data()
    if data.get("people_count") is None:
        await message.answer("Сначала укажите, на сколько человек готовим (число или кнопка).")
        return
    files: list[dict] = data.get("files") or []
    doc = message.document
    files.append({"name": doc.file_name or doc.file_unique_id, "file_id": doc.file_id})
    await state.update_data(files=files)
    key = f"menu:{message.from_user.id}:{message.chat.id}"
    await redis_stub.set(key, json.dumps({"people_count": data.get("people_count"), "files": files}, ensure_ascii=False))
    count = len(files)
    await message.answer(
        f"Принято. Файлов: {count}. Отправьте ещё или нажмите «Готово, анализировать».",
        reply_markup=_keyboard_ready(),
    )


@router.callback_query(F.data == "menu:ready", StateFilter(MenuState.waiting_files))
async def on_ready_analyze(callback: CallbackQuery, state: FSMContext) -> None:
    """По кнопке «Готово» — заглушка анализа и отправка кнопки Web App «Открыть список»."""
    from utils.config import MINI_APP_LIST_URL

    data = await state.get_data()
    files = data.get("files") or []
    people_count = data.get("people_count") or 2
    if not files:
        await callback.answer("Сначала отправьте хотя бы один файл (меню или рецепты).", show_alert=True)
        return
    await callback.message.edit_text("Анализирую...")
    # Заглушки парсинга и AI — без вызова реальных API
    summary = await _stub_analyze(files, people_count)
    await callback.message.answer(
        f"Готово! {summary}",
        reply_markup=_keyboard_open_list(MINI_APP_LIST_URL),
    )
    await state.clear()
    await callback.answer()
