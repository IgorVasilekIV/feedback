from aiogram import Router, F, Bot
from aiogram.types import Message
from aiogram.enums import ChatType
from aiogram.filters import Command, CommandObject
from aiogram.exceptions import TelegramBadRequest
from utils import IsStaff, is_staff
import database as db
from config import OWNER_ID, CHAT_ID

adm_router = Router()

@adm_router.message(
    Command("ban"),
    IsStaff(),
    (F.chat.type == ChatType.PRIVATE) | (F.chat.id == CHAT_ID),
    ~F.from_user.is_bot
)
async def adm_ban(message: Message, bot: Bot, cmd: CommandObject):
    uid = None
    if cmd.args:
        try:
            uid = int(cmd.args.strip())
        except ValueError:
            await message.reply("<tg-emoji emoji-id='6030347423199531951'>☝️</tg-emoji> Вы должны указать айди кого забанить, или написать в нужный топик\n\n<code>/ban 12345678</code>", parse_mode='HTML')
            return
    elif message.chat.id == CHAT_ID:
         thread_id = message.message_thread_id
         if thread_id and thread_id != 1:
             uid = db.topic_info(thread_id)
             
    if uid is None:
        await message.reply("<tg-emoji emoji-id='6030347423199531951'>☝️</tg-emoji> Вы должны указать айди кого забанить, или написать в нужный топик\n\n<code>/ban 12345678</code>", parse_mode='HTML')
        return
    
    if await is_staff(bot, uid):
        await message.reply("<tg-emoji emoji-id='6030347423199531951'>☝️</tg-emoji> Так не получится, он админ", parse_mode='HTML')
        return
    
    db.add_ban(uid)
    await message.reply(f"<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji> <code>{uid}</code> забанен", parse_mode='HTML')
    try:
        await bot.send_message(uid, "<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji> <b>Вы были заблокированы и не можете больше использовать бота</b>", parse_mode='HTML')
    except TelegramBadRequest:
        pass

@adm_router.message(
    Command("unban"),
    IsStaff(),
    (F.chat.type == ChatType.PRIVATE) | (F.chat.id == CHAT_ID),
    ~F.from_user.is_bot
)
async def adm_unban(message: Message, bot: Bot, cmd: CommandObject):
    uid = None
    if cmd.args:
        try:
            uid = int(cmd.args.strip())
        except ValueError:
            await message.reply("<tg-emoji emoji-id='6030347423199531951'>☝️</tg-emoji> Вы должны указать айди кого разбанить, или написать в нужный топик\n\n<code>/unban 12345678</code>", parse_mode='HTML')
            return
    elif message.chat.id == CHAT_ID:
         thread_id = message.message_thread_id
         if thread_id and thread_id != 1:
             uid = db.topic_info(thread_id)
             
    if uid is None:
        await message.reply("<tg-emoji emoji-id='6030347423199531951'>☝️</tg-emoji> Вы должны указать айди кого разбанить, или написать в нужный топик\n\n<code>/unban 12345678</code>", parse_mode='HTML')
        return
    
    db.remove_ban(uid)
    await message.reply(f"<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji> <code>{uid}</code> разбанен", parse_mode='HTML')
    

@adm_router.message(F.chat.id == CHAT_ID, IsStaff(), ~F.from_user.is_bot)
async def adm_reply(message: Message, bot: Bot):
    if message.text.startswith("."):
        return
    thread_id = message.message_thread_id
    if not thread_id or thread_id == 1:
        return
    uid = db.topic_info(thread_id)
    if uid is None: return
    await message.send_copy(uid)