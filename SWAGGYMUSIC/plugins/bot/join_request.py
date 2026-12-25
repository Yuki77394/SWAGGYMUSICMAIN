
# =======================================================
# 📩 JOIN REQUEST → PRIVATE WELCOME
# Original code ©️ kirti Bots (kirtibots), MIT License
# =======================================================

import html
import random

from pyrogram import filters
from pyrogram.enums import ButtonStyle, ParseMode
from pyrogram.types import (
    CallbackQuery,
    ChatJoinRequest,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

import config
from SWAGGYMUSIC import app
from SWAGGYMUSIC.utils.database import get_assistant, get_lang
from strings import get_string


@app.on_chat_join_request(group=10)
async def join_request_welcome(client, request: ChatJoinRequest):

    user = request.from_user

    if not user:
        return

    try:
        assistant = await get_assistant(request.chat.id)

        if assistant and user.id == assistant.id:
            return

        language = await get_lang(request.chat.id)
        _ = get_string(language)

        user_chat_id = (
            getattr(request, "user_chat_id", None) or user.id
        )

        group_title = html.escape(
            request.chat.title or "ᴛʜɪs ɢʀᴏᴜᴘ"
        )

        caption = (
            f'<tg-emoji emoji-id="5983342699816685361">👑</tg-emoji> '
            f'<b><tg-emoji emoji-id="5983208078361761545">˹</tg-emoji>'
            f'ᴡєʟᴄᴏϻє, {user.mention}˼</b>\n\n'

            f'⚡️<b><tg-emoji emoji-id="5983208078361761545">˹</tg-emoji>'
            f'ʏᴏᴜʀ ʀєǫᴜєsᴛ ᴛᴏ ᴊᴏɪη {group_title} '
            f'ʜᴧs ʙєєη ʀєᴄєɪᴠєᴅ˼</b>\n\n'

            f'⚡️<b>˹єηᴊσʏ ᴜηʟɪϻɪᴛєᴅ ϻᴜsɪᴄ ᴧηᴅ ᴠɪʙєs˼</b>\n\n'

            f'🚀 <b><tg-emoji emoji-id="5258332798409783582">ʜ</tg-emoji>'
            f'ɪɢʜ ǫᴜᴧʟɪᴛʏ ϻᴜsɪᴄ</b>\n'

            f'🚀 <b><tg-emoji emoji-id="5258332798409783582">ғᴧ</tg-emoji>'
            f'sᴛ & sϻᴏᴏᴛʜ ᴘʟᴧʏʙᴧᴄᴋ</b>\n'

            f'🚀 <b>s<tg-emoji emoji-id="5258332798409783582">ᴛᴧ</tg-emoji>'
            f'ʙʟє ϻᴜsɪᴄ єxᴘєʀɪєηᴄє</b>\n\n'

            f'♨️<b>˹ᴜsє /start ᴛᴏ ʙєɢɪη˼</b>'
        )

        keyboard = InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton(
                        "ᴍσʀє ɪηғσ",
                        callback_data="abot_cb",
                        style=ButtonStyle.PRIMARY,
                    )
                ],
                [
                    InlineKeyboardButton(
                        "ᴜᴘᴅᴧᴛєs",
                        url=config.SUPPORT_CHANNEL,
                        style=ButtonStyle.SUCCESS,
                    ),
                    InlineKeyboardButton(
                        "sᴜᴘᴘσʀᴛ",
                        url=config.SUPPORT_CHAT,
                        style=ButtonStyle.DANGER,
                    ),
                ],
            ]
        )

        await app.send_photo(
            chat_id=user_chat_id,
            photo=random.choice(config.START_VIDS),
            has_spoiler=True,
            caption=caption,
            parse_mode=ParseMode.HTML,
            reply_markup=keyboard,
        )

    except Exception as ex:
        print(
            f"[JOIN REQUEST] {type(ex).__name__}: {ex}"
        )


@app.on_callback_query(
    filters.regex(r"^abot_cb$") & ~config.BANNED_USERS
)
async def join_request_more_info(client, query: CallbackQuery):

    await query.answer(
        "🎧 Music bot for Telegram voice chats.\n\n"
        "Add me to your group, make me admin, "
        "then use /play with a song name.\n\n"
        "Send /start for all commands.",
        show_alert=True,
    )
