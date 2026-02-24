
from aiogram import F, Router
from aiogram.types import CallbackQuery, Message

import database.MOCK
import keyboards.admin_keyboards as kb_admin
import keyboards.curator_keyboards as kb_curator
import keyboards.start_menu_keyboards as kb_start
from handlers.start import ADMIN_ID
from aiogram.fsm.context import FSMContext
router = Router()


# async def _send_curator_menu_message(message: Message):
#     await message.answer('Меню:', reply_markup=kb_start.start_menu_curator_keyboard())


@router.callback_query(F.data == 'back_curator')
async def back_to_curator_menu(call: CallbackQuery, state: FSMContext):
    await state.clear()
    await call.message.edit_text('Меню:', reply_markup=kb_start.start_menu_curator_keyboard())


@router.callback_query(F.data == 'toggle_neuro')
async def toggle_neurocurator(callback: CallbackQuery):
    database.MOCK.NEUROCURATOR_ENABLED = not database.MOCK.NEUROCURATOR_ENABLED
    if database.MOCK.NEUROCURATOR_ENABLED:
        database.MOCK.NEUROCURATOR_TEXT = '🟢 Нейрокуратор: ВКЛЮЧЕН'
    else:
        database.MOCK.NEUROCURATOR_TEXT = '🔴 Нейрокуратор: ВЫКЛЮЧЕН'
    await callback.answer('Статус нейрокуратора изменён')
    if callback.from_user.id in ADMIN_ID:
        await callback.message.edit_reply_markup(reply_markup=kb_start.start_menu_admin_keyboard())
    else:
        await callback.message.edit_reply_markup(reply_markup=kb_start.start_menu_curator_keyboard())


@router.callback_query(F.data == 'add_client')
async def add_client(callback: CallbackQuery):
    await callback.answer('Функция добавления клиента пока не реализована')


@router.callback_query(F.data == 'clients_list')
async def clients_list(callback: CallbackQuery):
    call = 'back_admin' if callback.from_user.id in ADMIN_ID else 'back_curator'
    await callback.message.edit_text('Список клиентов:', reply_markup=kb_curator.build_client_list_keyboard(callback=call))


@router.callback_query(F.data.startswith('page_'))
async def clients_page(callback: CallbackQuery):
    page = int(callback.data.split('_')[-1])
    call = 'back_admin' if callback.from_user.id in ADMIN_ID else 'back_curator'
    keyboard = kb_curator.build_client_list_keyboard(
        callback=call, page=page)
    await callback.message.edit_text('Список клиентов:', reply_markup=keyboard)


@router.callback_query(F.data.startswith("client_"))
async def client_selected(callback: CallbackQuery):
    parts = callback.data.split("_")
    chat_id = int(parts[1])
    client_id = int(parts[2])
    client = database.MOCK.MOCK_CLIENTS[chat_id][client_id]

    text = (
        f"Выбранный клиент: {client['name']}\n"
        f"TG ID: {client['tg_id']}\n"
        f"Пол: "
    )
    await callback.message.edit_text(text, reply_markup=kb_start.back_keyboard('clients_list'))


@router.callback_query(F.data.startswith('chat_'))
async def show_chat_menu(callback: CallbackQuery):
    chat_id = int(callback.data.split('_')[1])
    chat = database.MOCK.MOCK_CHATS[chat_id]

    await callback.message.edit_text(f'ID чата: {chat["chat_id"]}. ID ответственного куратора: {chat["curator_id"]}', reply_markup=kb_curator.build_chat_menu_keyboard(chat_id))


@router.callback_query(F.data.startswith('toggle_neuro_'))
async def toggle_neuro(callback: CallbackQuery):
    chat_id = int(callback.data.split('_')[2])
    database.MOCK.NEUROCURATOR_ENABLED_CHAT[chat_id] = not database.MOCK.NEUROCURATOR_ENABLED_CHAT[chat_id]
    await callback.message.edit_reply_markup(reply_markup=kb_curator.build_chat_menu_keyboard(chat_id))
    await callback.answer('Нейрокуратор переключён')


@router.callback_query(F.data.startswith('toggle_weekly_'))
async def toggle_weekly(callback: CallbackQuery):
    chat_id = int(callback.data.split('_')[2])
    database.MOCK.WEEKLY_REPORTS_ENABLED[chat_id] = not database.MOCK.WEEKLY_REPORTS_ENABLED[chat_id]
    await callback.message.edit_reply_markup(reply_markup=kb_curator.build_chat_menu_keyboard(chat_id))
    await callback.answer('Еженедельные отчёты переключены')
