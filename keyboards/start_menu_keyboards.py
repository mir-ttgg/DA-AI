from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

import database.MOCK


def get_base_kb():

    return [
        [InlineKeyboardButton(
            text=database.MOCK.NEUROCURATOR_TEXT,
            callback_data='toggle_neuro'
        )],
        [InlineKeyboardButton(
            text='Добавить чат с клиентом', callback_data='add_client')],
        [InlineKeyboardButton(
            text='📋 Список клиентов', callback_data='clients_list')]
    ]


# BASE_KB = [
#     [InlineKeyboardButton(
#         text=NEUROCURATOR_TEXT,
#         callback_data='toggle_neuro'
#     )],
#     [InlineKeyboardButton(
#         text='Добавить чат с клиентом', callback_data='add_client')],
#     [InlineKeyboardButton(
#         text='📋 Список клиентов', callback_data='clients_list')]
# ]

ADMIN_KB = [
    [InlineKeyboardButton(
        text='📋 Управление кураторами', callback_data='curators')],
    [InlineKeyboardButton(
        text='📚 Управление БЗ', callback_data='knowledge_base')]
]


def start_menu_curator_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=get_base_kb())


def start_menu_admin_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=get_base_kb() + ADMIN_KB)


def back_keyboard(callback: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text='◀️ Назад', callback_data=callback)]
    ])
