from aiogram import types
from aiogram.fsm.context import FSMContext
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram import Router
import keyboards.start_menu_keyboards as kb
from aiogram import F

from os import getenv
from database.MOCK import MOCK_CURATOR


router = Router()

ADMIN_ID: list[int] = [int(x)
                       for x in getenv('MANAGER_ID', '').split(',') if x]


@router.message(F.user.id.not_in_(ADMIN_ID + list(MOCK_CURATOR.keys())))
async def error_menu(message: Message):
    return await message.answer('❌ У вас нет доступа')


@router.message(CommandStart())
async def start_menu(message: Message, state: FSMContext):
    if message.from_user.id in ADMIN_ID:
        await message.answer(
            'Меню: админа',
            reply_markup=kb.start_menu_admin_keyboard()
        )
    else:
        await message.answer(
            'Меню:',
            reply_markup=kb.start_menu_curator_keyboard()
        )
