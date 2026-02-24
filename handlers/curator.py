
from aiogram.types import CallbackQuery, Message
from aiogram import Router
import keyboards.start_menu_keyboards as kb_start
import keyboards.curator_keyboards as kb_curator
import keyboards.admin_keyboards as kb_admin
from aiogram import F
from handlers.start import ADMIN_ID
from database.MOCK import MOCK_CHATS, MOCK_CLIENTS, NEUROCURATOR_ENABLED, NEUROCURATOR_ENABLED_CHAT, WEEKLY_REPORTS_ENABLED


router = Router()


@router.callback_query(F.data == 'toggle_neuro')
async def toggle_neurocurator(callback: CallbackQuery):
    global NEUROCURATOR_ENABLED, NEUROCURATOR_TEXT
    NEUROCURATOR_ENABLED = not NEUROCURATOR_ENABLED
    if NEUROCURATOR_ENABLED:
        NEUROCURATOR_TEXT = '🟢 Нейрокуратор: ВКЛЮЧЕН'
    else:
        NEUROCURATOR_TEXT = '🔴 Нейрокуратор: ВЫКЛЮЧЕН'
    await callback.answer('Статус нейрокуратора изменён')
    if callback.from_user.id in ADMIN_ID:
        await callback.message.edit_reply_markup(reply_markup=kb_start.start_menu_admin_keyboard())
    else:
        await callback.message.edit_reply_markup(reply_markup=  kb_start.start_menu_curator_keyboard())


@router.callback_query(F.data == 'add_client')
async def add_client(callback: CallbackQuery):
    await callback.answer('Функция добавления клиента пока не реализована')


@router.callback_query(F.data == 'clients_list')
async def clients_list(callback: CallbackQuery):
    await callback.message.answer('Список клиентов:', reply_markup=kb_curator.build_client_list_keyboard())


@router.callback_query(F.data.startswith('chat_'))
async def show_chat_menu(callback: CallbackQuery):
    chat_id = int(callback.data.split('_')[1])
    chat = MOCK_CHATS[chat_id]
    await callback.message.edit_text(f'Управление чатом: {chat["name"]}', reply_markup=kb_curator.build_chat_menu_keyboard(chat_id))


@router.callback_query(F.data.startswith('toggle_neuro_'))
async def toggle_neuro(callback: CallbackQuery):
    chat_id = int(callback.data.split('_')[2])
    NEUROCURATOR_ENABLED_CHAT[chat_id] = not NEUROCURATOR_ENABLED_CHAT[chat_id]
    await callback.message.edit_reply_markup(reply_markup=kb_curator.build_chat_menu_keyboard(chat_id))
    await callback.answer('Нейрокуратор переключён')


@router.callback_query(F.data.startswith('toggle_weekly_'))
async def toggle_weekly(callback: CallbackQuery):
    chat_id = int(callback.data.split('_')[2])
    WEEKLY_REPORTS_ENABLED[chat_id] = not WEEKLY_REPORTS_ENABLED[chat_id]
    await callback.message.edit_reply_markup(reply_markup=kb_curator.build_chat_menu_keyboard(chat_id))
    await callback.answer('Еженедельные отчёты переключены')
