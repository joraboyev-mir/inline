import asyncio
from os import getenv
from dotenv import load_dotenv

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from buttons import inline
load_dotenv()

TOKEN = getenv("BOT_TOKEN")

dp = Dispatcher()


# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Ashomekuum😊 {message.from_user.full_name}! ",reply_markup=inline)

@dp.callback_query()
async def callback_query_handler(message: CallbackQuery) -> None:
    if message.data=="sovga":
        await message.answer("🥴")
        await message.message.answer("🫴🏻ma uka🖐🏻")
    elif message.data=="ish":
        await message.answer("😶‍🌫️")
        await message.message.answer("Qidirda ishni men senga qayerdan topaman ishni?")


@dp.callback_query()
async def callback_quer(message: CallbackQuery) -> None:
    if message.data=="pul":
        await message.answer("🥴")
        await message.message.answer("Ishlab top pulni hozir senga hechkim shunchaki bermaydi")

    elif message.data=="uyqu":
        await message.answer("🥴")
        await message.message.answer("Ishlarni erta qilda, telefon oynamasdan uxlashkerak ")







@dp.callback_query()
async def mj2(messa: CallbackQuery) -> None:
    if messa.data=="pul":
        await messa.answer("🥴")
        await messa.message.answer("Ishlab top pulni hozir senga hechkim shunchaki bermaydi")

@dp.callback_query()
async def mj3(mes: CallbackQuery) -> None:
    if mes.data=="uyqu":
        await mes.answer("🥴")
        await mes.message.answer("Ishlarni erta qilda, telefon oynamasdan uxlashkerak ")

@dp.callback_query()
async def mj4(me: CallbackQuery) -> None:
    if me.data=="dam":
        await me.answer("🥴")
        await me.message.answer("Ishlarni tugatda dam ol")

@dp.callback_query()
async def mj5(mj: CallbackQuery) -> None:
    if mj.data=="tinchlik":
        await mj.answer("🥴")
        await mj.message.answer("E ishlarni hammasini tashlada kimdirdan 10k $ qarz olda TAILAN ga survor. Hech bolmasa 1 hafta tinch bolasan")
# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())