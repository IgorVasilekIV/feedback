from aiogram.filters import BaseFilter
from aiogram import Bot
from aiogram.types import Message
from aiogram.exceptions import TelegramBadRequest
from html import escape
from config import OWNER_ID, CHAT_ID

async def is_staff(bot: Bot, user_id: int) -> bool:
    if user_id == OWNER_ID:
        return True
    try:
        member = await bot.get_chat_member(CHAT_ID, user_id)
    except TelegramBadRequest:
        return False
    return member.status in ("administrator", "creator")

def html_escape(text: str) -> str:
    return escape(text, quote=True).replace("\n", "\\n").replace("\r", "\\r")


class IsStaff(BaseFilter):
    async def __call__(self, message: Message, bot: Bot) -> bool:
        return await is_staff(bot, message.from_user.id)