from aiogram import Router, F, Bot
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.enums import ChatType
import database as db
from utils import html_escape
from dotenv import load_dotenv; from os import getenv


load_dotenv()
chat_id = int(getenv("CHAT_ID"))
user_router = Router(); user_router.message.filter(F.chat.type == ChatType.PRIVATE)

@user_router.message(Command("start"))
async def cmd_start(message: Message, bot: Bot):
    await message.answer("Привет! Пиши мне, я всё передам.\nТолько пожалуйста, соблюдай правила nometa.xyz\n\nЗабанить я могу за пару секунд. А разбанить уже целый квест.")
    new, topic_id = await db.user_add(
            message.from_user.id,
            message.from_user.username or message.from_user.full_name,
            bot
        )
    if new:
        try:
            msg = await bot.send_message(
                chat_id=chat_id,
                text=(
                    "<tg-emoji emoji-id=5994809115740737538>🐱</tg-emoji> "
                    f"<a href='tg://openmessage?user_id={message.from_user.id}'>{html_escape(message.from_user.full_name)}</a>\n"
                    f"[@{message.from_user.username}] / <code>{message.from_user.id}</code>"
                ),
                parse_mode="HTML",
                message_thread_id=topic_id
            )
            await msg.pin(disable_notification=False)
        except Exception as e:
            await bot.send_message(chat_id=chat_id, text=f"⚠️ Не удалось отправить сообщение от {message.from_user.id}:\n<blockquote expandable><code>{e}</code></blockquote>", message_thread_id=topic_id)

@user_router.message()
async def user_msg(message: Message, bot: Bot):
    if db.is_banned(message.from_user.id):
        await message.answer("<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji> Доступ запрещён", parse_mode="HTML")
        return
    _, topic_id = await db.user_add(
        message.from_user.id,
        message.from_user.username or html_escape(message.from_user.full_name),
        bot,
    )
    await message.send_copy(chat_id=chat_id, message_thread_id=topic_id)