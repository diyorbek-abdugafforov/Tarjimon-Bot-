import asyncio
from aiogram import Bot, Dispatcher, Router, F
from aiogram.filters import Command, or_f
from aiogram.types import Message,CallbackQuery
import googletrans
from tarjimon import tarjimon
from keyboards import til, admin_link
from button_keyboard import button

TOKEN = "bot token your"


bot = Bot(token=TOKEN)
dp = Dispatcher()



@dp.message(Command("start"))
async def start_handler(message: Message):
    await message.answer(
        f"<b>Assalomu alaykum! 👋\nMen Tarjimon Botman.\nMenga tarjima qilish uchun xabar yuboring. \n\n<blockquote>@tarjimon_ku_bot</blockquote></b>",
        parse_mode="HTML",
        reply_markup=button(),
        message_effect_id="5046509860389126442"
        )


@dp.message(or_f(F.text == "👨‍💻 Dasturchi haqida", Command("help")))
async def dasturchi_info(message: Message):
    text = (
        "✨ <b>Dasturchi haqida ma'lumot</b> ✨\n\n"
        "👤 <b>Ism-sharif:</b> Diyorbek Abdug'afforov\n"
        "💼 <b>Yo'nalish:</b> Python / Backend & Bot Developer\n"
        "🌐 <b>Loyiha:</b> Translate Bot (Tarjimon)\n\n"
        "📌 <i>Ushbu bot matnlarni tezkor va aniq tarjima qilish uchun yaratilgan. "
        "Taklif va savollar bo'lsa, quyidagi havolalar orqali bog'lanishingiz mumkin.</i>"
    )
    await message.answer(
        text=text,
        reply_markup=admin_link(), 
        parse_mode="HTML"
        )

@dp.message(or_f((F.text == "📗 Qo'llanma"), Command("info")))
async def guide_handler(message: Message):
    info_text = (
    "📖 <b>Botdan foydalanish qo'llanmasi</b>\n\n"
    "Bot 🇺🇿 <b>O'zbek</b>, 🇷🇺 <b>Rus</b> va 🇬🇧 <b>Ingliz</b> tillari o'rtasida tezkor tarjima qiladi.\n\n"
    "<b>Qanday ishlatiladi?</b>\n"
    "1️⃣ Kerakli tarjima yo'nalishini tanlang.\n"
    "2️⃣ Matn yoki so'zni yuboring.\n"
    "3️⃣ Tayyor tarjimani qabul qilib oling.\n\n"
    "💬 <i>Savol va takliflar bo'lsa, '👨‍💻 Dasturchi haqida' bo'limi orqali bog'laning.</i>"
)
    
    await message.answer(text=info_text, parse_mode="HTML")
    


@dp.callback_query()
async def tugmalar(callback: CallbackQuery):
    print(callback.data)
    if callback.data == 'del':
        await callback.message.delete()
        return

    matn = await tarjimon(callback.message.text, callback.data)

    await callback.message.edit_text(text = matn, reply_markup=til())
    await callback.answer()

@dp.message()
async def matn(message: Message):
    if message.text:
        
        await message.answer(
            message.text, 
            reply_markup=til()
            ),
        return

    await message.reply(
        "‼️ Tarjima qilish uchun matnni menga yuboring!‼️ ",
    )


        
       
async def main():
    print("Bot ishladi..")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())