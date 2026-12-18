from aiogram import Bot, Dispatcher, types
from asyncio import run 
from functions import start_message,namaz_time
from functions import router


dp = Dispatcher()
bot = Bot("9188794218:AAGCoaVp3tBOQNt1dIE4Fxo5BkV7S8ZAT4U")

async def start():
    dp.include_router(router)
    await dp.star_polling(bot)

run(start())