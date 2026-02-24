from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from database.MOCK import (MOCK_CHATS, MOCK_CLIENTS, NEUROCURATOR_ENABLED,
                           NEUROCURATOR_ENABLED_CHAT, WEEKLY_REPORTS_ENABLED)


def build_client_list_keyboard(callback, page=0, per_page=7) -> InlineKeyboardMarkup:
    buttons = [
        [InlineKeyboardButton(
            text=chat['name'], callback_data=f'chat_{chat_id}')]
        for chat_id, chat in list(MOCK_CHATS.items())[page*per_page:(page+1)*per_page]
    ]

    if page > 0:
        buttons.append([InlineKeyboardButton(
            text='◀️ Назад', callback_data=f'page_{page-1}')])

    if len(MOCK_CHATS) > (page+1)*per_page:
        buttons.append([InlineKeyboardButton(
            text='▶️ Вперед', callback_data=f'page_{page+1}')])

    buttons.append([InlineKeyboardButton(
        text='⬅️ В меню', callback_data=callback)])

    return InlineKeyboardMarkup(inline_keyboard=buttons)


def build_chat_menu_keyboard(chat_id: int) -> InlineKeyboardMarkup:
    clients = MOCK_CLIENTS[chat_id]

    buttons = [
        [InlineKeyboardButton(
            text=f"Клиент: {c['name']}", callback_data=f"client_{chat_id}_{c['tg_id']}")]
        for c in clients
    ]
    buttons.append([InlineKeyboardButton(
        text='Summary', callback_data='clients_list')])  # Времянка
    buttons.append([InlineKeyboardButton(
        text='Добавить клиента', callback_data='clients_list')])  # Времянка
    buttons.append([InlineKeyboardButton(
        text='Аккаунт для уведомлений', callback_data='clients_list')])  # Времянка
    buttons.append([InlineKeyboardButton(
        text='Удалить чат с клиентом', callback_data='clients_list')]) # Времянка

    if NEUROCURATOR_ENABLED_CHAT[chat_id]:
        neuro_text = "🟢 Нейрокуратор: ВКЛЮЧЕН"
    else:
        neuro_text = "🔴 Нейрокуратор: ВЫКЛЮЧЕН"

    buttons.append([InlineKeyboardButton(text=neuro_text,
                   callback_data=f"toggle_neuro_{chat_id}")])

    # if WEEKLY_REPORTS_ENABLED[chat_id]:
    #     weekly_text = "✅ ВКЛ еженедельные отчёты"
    # else:
    #     weekly_text = "❌️ ВЫКЛ еженедельные отчёты"

    # buttons.append([InlineKeyboardButton(text=weekly_text,
    #                callback_data=f"toggle_weekly_{chat_id}")])

    buttons.append([InlineKeyboardButton(
        text="Назад", callback_data='clients_list')])
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def build_client_info_keyboard(chat_id: int, tg_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Информация о клиенте",
                              callback_data=f"info_{chat_id}_{tg_id}")],
        [InlineKeyboardButton(
            text="Изменить", callback_data=f"edit_info_{chat_id}_{tg_id}")],
        [InlineKeyboardButton(
            text="Summary", callback_data=f"summary_{chat_id}_{tg_id}")],
        [InlineKeyboardButton(
            text="Назад", callback_data=f"back_chat_{chat_id}")]
    ])
