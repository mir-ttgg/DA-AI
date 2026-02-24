from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from database.MOCK import NEUROCURATOR_TEXT

BASE_KB = [
    [InlineKeyboardButton(
        text=NEUROCURATOR_TEXT,
        callback_data='toggle_neuro'
    )],
    [InlineKeyboardButton(
        text='Добавить чат с клиентом', callback_data='add_client')],
    [InlineKeyboardButton(
        text='📋 Список клиентов', callback_data='clients_list')]
]

ADMIN_KB = [
    [InlineKeyboardButton(
        text='📋 Управление кураторами', callback_data='curators')],
    [InlineKeyboardButton(
        text='📚 Управление БЗ', callback_data='knowledge_base')]
]


def start_menu_curator_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=BASE_KB)


def start_menu_admin_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=BASE_KB + ADMIN_KB)


def back_keyboard(callback: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text='◀️ Назад', callback_data=callback)]
    ])
