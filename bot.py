import asyncio
import json
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton, MenuButtonWebApp

TOKEN = "9153734959:AAGXQ7GGnC73rt7cHvoiZivuwL6Z0Effdc8"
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
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔥 Старт", web_app=WebAppInfo(url=WEBAPP_URL))]
    ])
    await message.answer(START_TEXT, reply_markup=kb, parse_mode="HTML")

@dp.message()
async def on_message(message: Message):
    if message.web_app_data:
        try:
            data = json.loads(message.web_app_data.data)
        except Exception:
            data = {"raw": message.web_app_data.data}

        if data.get("type") == "anonymous_spark":
            text = (data.get("message") or "").strip()
            if text:
                await bot.send_message(
                    ADMIN_ID,
                    f"🕯 Анонимная искра:\n\n{text}"
                )
            await message.answer("Сообщение отправлено ✨")
            return

    await message.answer("Нажми /start, чтобы открыть игру 🔥")

async def main():
    await bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(text="🔥 Старт", web_app=WebAppInfo(url=WEBAPP_URL))
    )
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
