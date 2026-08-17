from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


def button():
    return ReplyKeyboardMarkup(
        keyboard = [
            [KeyboardButton(text="👨‍💻 Dasturchi haqida", style='success')],
            [KeyboardButton(text="📗 Qo'llanma", style='primary')]
        ],
        resize_keyboard=True
    )
