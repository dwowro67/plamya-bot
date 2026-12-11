import asyncio
import json
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    MenuButtonWebApp,
    Message,
    WebAppInfo,
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN") or "9153734959:AAGxrle1kFd5KLLLn0BbT1tJGpjwbMyVgqw"
ADMIN_ID = 5726944865
WEBAPP_URL = "https://dwowro67.github.io/plamya-game/"

bot = Bot(token=TOKEN)
dp = Dispatcher()

START_TEXT = (
    "Привет! Это игра команды «ПЛАМЯ» 🔥\n\n"
    "У каждого есть своя искра. Иногда ей нужно лишь немного помочь, чтобы разгореться.\n\n"
    "Нажимай «Старт», присоединяйся к игре и приходи голосовать за нас <b>25 декабря</b>!"
)


@dp.message(CommandStart())
async def start(message: Message):
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔥 Старт", web_app=WebAppInfo(url=WEBAPP_URL))]
        ]
    )
    await message.answer(START_TEXT, reply_markup=kb, parse_mode="HTML")


@dp.message()
async def on_message(message: Message):
    if message.web_app_data:
        raw_data = message.web_app_data.data
        logging.info("Получены данные из WebApp: %s", raw_data)

        try:
            data = json.loads(raw_data)
        except Exception:
            data = {"raw": raw_data}

        if data.get("type") == "anonymous_spark":
            text = (data.get("message") or "").strip()
            if text:
                try:
                    await bot.send_message(
                        ADMIN_ID,
                        f"🕯 Анонимная искра:\n\n{text}",
                    )
                    await message.answer("Сообщение отправлено ✨")
                except Exception as e:
                    logging.error("Не удалось отправить сообщение админу: %s", e)
                    await message.answer(
                        "Не получилось доставить сообщение 😔 Попробуй позже или напиши напрямую."
                    )
            else:
                await message.answer("Сообщение пустое — напиши что-нибудь перед отправкой ✨")
            return

    await message.answer("Нажми /start, чтобы открыть игру 🔥")


async def main():
    await bot.delete_webhook(drop_pending_updates=False)
    await bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(text="🔥 Старт", web_app=WebAppInfo(url=WEBAPP_URL))
    )
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
