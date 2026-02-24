from aiogram import F, Router, types
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, Message
from loguru import logger

import keyboards.admin_keyboards as kb_admin
# Импортировано, но не используется в предоставленном фрагменте. Оставлено для полноты.
import keyboards.curator_keyboards as kb_curator
import keyboards.start_menu_keyboards as kb_start
from database.MOCK import MOCK_CURATOR

router = Router()


class AddCurator(StatesGroup):
    waiting_for_user_id = State()


class DeleteCurator(StatesGroup):
    waiting_for_user_id = State()


async def _send_admin_menu_message(message: Message):
    await message.answer('Меню:', reply_markup=kb_start.start_menu_admin_keyboard())


@router.callback_query(F.data == 'back_admin')
async def back_to_admin_menu(call: CallbackQuery, state: FSMContext):
    await state.clear()
    await call.message.edit_text('Меню:', reply_markup=kb_start.start_menu_admin_keyboard())


@router.callback_query(F.data == 'curators')
async def manage_curators(call: CallbackQuery):
    text = ''
    for id, username in MOCK_CURATOR.items():
        text += f'TG ID: {id} | @{username}\n'
    await call.message.edit_text(
        text,
        reply_markup=kb_admin.curator_management_keyboard()
    )


@router.callback_query(F.data == 'add_curator')
async def add_curator(call: types.CallbackQuery, state: FSMContext):
    await call.message.edit_text(
        'Пожалуйста, отправьте Telegram ID пользователя, которого нужно сделать куратором.',
        reply_markup=kb_start.back_keyboard('back_admin')
    )
    await state.set_state(AddCurator.waiting_for_user_id)


@router.message(AddCurator.waiting_for_user_id)
async def process_add_curator(message: Message, state: FSMContext):
    try:
        user_id = int(message.text)
        if user_id in MOCK_CURATOR:
            await message.answer('Пользователь с этим Telegram ID уже добавлен как куратор')
        else:
            MOCK_CURATOR[user_id] = f'{user_id}'
            logger.info(
                f'Добавлен новый куратор: TG ID {user_id} админом {message.from_user.id}')
            await message.answer('Куратор добавлен')
            await _send_admin_menu_message(message)
            await state.clear()
    except ValueError:
        await message.answer('Пожалуйста, перепроверьте правильность TG ID и введите заново', reply_markup=kb_start.back_keyboard('back_admin'))


@router.callback_query(F.data == 'delete_curator')
async def delete_curator(call: types.CallbackQuery, state: FSMContext):
    await call.message.edit_text(
        'Пожалуйста, отправьте Telegram ID пользователя, которого нужно удалить из кураторов.',
        reply_markup=kb_start.back_keyboard('back_admin')
    )
    await state.set_state(DeleteCurator.waiting_for_user_id)


@router.message(DeleteCurator.waiting_for_user_id)
async def process_delete_curator(message: Message, state: FSMContext):
    try:
        user_id = int(message.text)
        if user_id in MOCK_CURATOR:
            del MOCK_CURATOR[user_id]
            logger.info(
                f'Удален куратор: TG ID {user_id} админом {message.from_user.id}')
            await message.answer('Куратор удален')
            await _send_admin_menu_message(message)
            await state.clear()
        else:
            await message.answer('Пожалуйста, перепроверьте правильность TG ID и введите заново', reply_markup=kb_start.back_keyboard('back_admin'))

    except ValueError:
        await message.answer('Пожалуйста, перепроверьте правильность TG ID и введите заново', reply_markup=kb_start.back_keyboard('back_admin'))


@router.callback_query(F.data == 'knowledge_base')
async def knowledge_base_management(call: types.CallbackQuery):
    await call.message.edit_text(
        'Управление базой знаний',
        reply_markup=kb_admin.knowledge_base_management_keyboard()
    )


@router.callback_query(F.data == 'FAQ_info')
async def faq_info(call: types.CallbackQuery):
    await call.message.edit_text(
        'В процессе разработки',
        reply_markup=kb_start.back_keyboard('knowledge_base')
    )


@router.callback_query(F.data == 'rules')
async def rules(call: types.CallbackQuery):
    await call.message.edit_text(
        'В процессе разработки',
        reply_markup=kb_start.back_keyboard('knowledge_base')
    )


@router.callback_query(F.data == 'prohibitions')
async def prohibitions(call: types.CallbackQuery):
    await call.message.edit_text(
        'В процессе разработки',
        reply_markup=kb_start.back_keyboard('knowledge_base')
    )
