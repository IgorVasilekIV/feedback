from aiogram import Router, F, Bot
from aiogram.types import Message
from utils import IsChatAdmin
from dotenv import load_dotenv; from os import getenv
import database as db

load_dotenv()
adm_router = Router()
chat_id = int(getenv("CHAT_ID"))
OWNER_ID = int(getenv("OWNER_ID"))

@adm_router.message(F.chat.id == chat_id)
@adm_router.message(IsChatAdmin())
@adm_router.message(~F.from_user.is_bot)
async def adm_reply(message: Message, bot: Bot):
    thread_id = message.message_thread_id
    if not thread_id or thread_id == 1:
        return
    uid = db.topic_info(thread_id)
    if uid is None: return
    await message.send_copy(uid)