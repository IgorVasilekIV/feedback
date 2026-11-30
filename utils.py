from aiogram.filters import BaseFilter
from aiogram import Bot
from aiogram.types import Message

class IsChatAdmin(BaseFilter):
    async def __call__(self, message: Message, bot: Bot) -> bool:
        member = await bot.get_chat_member(message.chat.id, message.from_user.id)
        return member.status in ("administrator", "creator")