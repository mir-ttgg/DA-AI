from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def curator_management_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text='⬅️ В меню', callback_data='back_admin')],
        [InlineKeyboardButton(
            text='➕ Добавить куратора', callback_data='add_curator')],
        [InlineKeyboardButton(
            text='➖ Удалить куратора', callback_data='delete_curator')]
    ])


def knowledge_base_management_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text='FAQ и инфо про BFD', callback_data='FAQ_info')],
        [InlineKeyboardButton(
            text='Правила общения', callback_data='rules')],
        [InlineKeyboardButton(
            text='Запреты', callback_data='prohibitions')],
        [InlineKeyboardButton(
            text='◀️ Назад', callback_data='back_admin')],
    ])
