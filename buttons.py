from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

inline= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Sovg'a",callback_data="sovga"),InlineKeyboardButton(text="Ish",callback_data="ish")],
    [InlineKeyboardButton(text="Pul",callback_data="pul"),InlineKeyboardButton(text="Uyqu",callback_data="uyqu")],
    [InlineKeyboardButton(text="Dam",callback_data="dam"),InlineKeyboardButton(text="Tinchlik",callback_data="tinchlik")],
],resize_keyboard=True)