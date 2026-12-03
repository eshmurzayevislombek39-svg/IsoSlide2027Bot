import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from google import genai

BOT_TOKEN = os.environ["BOT_TOKEN"]
GEMINI_API_KEY = os.environ["GEMINI_API_KEY"]

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
client = genai.Client(api_key=GEMINI_API_KEY)


@dp.message(CommandStart())
async def start_handler(message: types.Message):
    await message.answer(
        "Assalomu alaykum! Men IsoSlide2027Botman. "
        "Mavzu yuboring, sizga ma'lumot va 10 varaqlik slayd rejasini tayyorlab beraman.@Eshmurzayev_Islom"
    )


@dp.message()
async def ai_handler(message: types.Message):
    if not message.text:
        return
    await message.bot.send_chat_action(chat_id=message.chat.id, action="typing")
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=(
            f"Quyidagi mavzu bo'yicha 10 ta slayd (1-slayddan 10-slaydgacha) uchun "
            f"aniq va tushunarli o'zbekcha matn va slayd rejasini tuzib ber:\n{message.text}"
        ),
    )
    text = response.text or "Javob qaytmadi."
    await message.answer(text[:4000])


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
