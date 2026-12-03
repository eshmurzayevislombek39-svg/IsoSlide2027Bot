import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from google import genai

BOT_TOKEN = os.getenv("BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
client = genai.Client(api_key=GEMINI_API_KEY)


@dp.message(CommandStart())
async def start_handler(message: types.Message):
    await message.answer(
        "Assalomu alaykum! Men IsoSlide2027Botman. "
        "Mavzu yuboring, sizga ma'lumot va slayd rejasini tayyorlab beraman!"
    )


@dp.message()
async def ai_handler(message: types.Message):
    if not message.text:
        return
    await message.bot.send_chat_action(chat_id=message.chat.id, action="typing")
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"Qisqa va tushunarli qilib o'zbek tilida javob ber: {message.text}",
    )
    await message.answer(response.text[:4000])


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
