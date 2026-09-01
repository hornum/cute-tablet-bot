from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

from cute_tablet_bot.service.user_service import get_or_create_user
from cute_tablet_bot.config import HELP_COMMAND_TEXT as HELP_TEXT
import cute_tablet_bot.bot.keyboards as kb
from cute_tablet_bot.texts import get_start_command_text

router = Router()


@router.message(CommandStart())
async def start(message: Message):
    user = await get_or_create_user(
        message.chat.id, message.from_user.id, message.from_user.username
    )

    text = get_start_command_text(
        f_name=user.username, help_text=HELP_TEXT
    )

    await message.reply(text=text,reply_markup=kb.main_menu_kb)

@router.message(Command('help'))
async def bot_help(message: Message):
    await message.reply(HELP_TEXT)
