import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

from ob_havo import weather_router
from video import router

BOT_TOKEN = "8202619451:AAFhrmj8VTXB2OE4KyiBdTkRIwX1mxBzNM8"

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Ob-havo")],
        [KeyboardButton(text="Video Yuklab olish")],
    ],
    resize_keyboard=True
)


@dp.message(CommandStart())
async def start(message):
    await message.answer("Assalomu alaykum", reply_markup=main_menu)


async def main():
    logging.basicConfig(level=logging.INFO)
    dp.include_router(weather_router)
    dp.include_router(router)
    await dp.start_polling(bot)


asyncio.run(main())
