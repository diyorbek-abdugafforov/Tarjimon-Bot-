from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup



def til():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text = "O'zbek 🇺🇿", callback_data="uz", style='primary'),
                InlineKeyboardButton(text = "Inglizcha 🇺🇸", callback_data="en", style='primary'),
                InlineKeyboardButton(text = "Ruscha 🇷🇺", callback_data="ru", style='primary')
            ],
            [
                InlineKeyboardButton(text = "O'chirish ❌", callback_data="del",style='danger')
            ]
        ]
    )


def admin_link():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
            InlineKeyboardButton(text="Admin 👨‍💻", url="https://t.me/Abdugafforov_Diyorbek", style='primary')
            ]
        ]
)