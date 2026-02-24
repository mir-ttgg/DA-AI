from os import getenv

from aiogram import F, Router, types
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from loguru import logger

import keyboards.start_menu_keyboards as kb
from database.MOCK import MOCK_CURATOR

router = Router()

ADMIN_ID: list[int] = [int(x)
                       for x in getenv('MANAGER_ID', '').split(',') if x]


@router.message(lambda message: message.from_user.id not in (ADMIN_ID + list(MOCK_CURATOR.keys())))
async def error_menu(message: Message):
    return await message.answer('❌ У вас нет доступа')


@router.message(CommandStart())
async def start_menu(message: Message, state: FSMContext):
    if message.from_user.id in ADMIN_ID:
        await message.answer(
            'Меню:',
            reply_markup=kb.start_menu_admin_keyboard()
        )
    else:
        await message.answer(
            'Меню:',
            reply_markup=kb.start_menu_curator_keyboard()
        )
