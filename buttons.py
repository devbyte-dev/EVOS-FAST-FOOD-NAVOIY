from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

menuBtn = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Lavashlar"), KeyboardButton(text="Burgerlar")],
    [KeyboardButton(text="KartoshkaFri"), KeyboardButton(text="Ichimliklar")],
    [KeyboardButton(text="Sub"), KeyboardButton(text="Hod_Dog")],
    [KeyboardButton(text="Combolar"), KeyboardButton(text="Savat(Buyurtmalaringiz)")]
], resize_keyboard=1)


Hod_Dog = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Mini Hod-Dog", callback_data="mini_Hod-dog"), InlineKeyboardButton(text="Hod-Dog", callback_data="hot_dog")],
    [InlineKeyboardButton(text="Hot-Dog Dabl", callback_data="hot_dog_dabl")]
])

Lavashlar = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Tovuqli", callback_data="tovuqli"), InlineKeyboardButton(text="Pishloqli", callback_data="pishloqli")],
    [InlineKeyboardButton(text="Mol-Go'shtli", callback_data="mol_go'shtli"), InlineKeyboardButton(text="Qo'y-Go'shti", callback_data="qo'y_go'shtli")]
])

Burgerlar = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Tovuqli", callback_data="tovuqli"), InlineKeyboardButton(text="Mol-Go'shtli", callback_data="mol_go'shtli")],
    [InlineKeyboardButton(text="Qo'y-Go'shtli", callback_data="qo'y_go'shtli"), InlineKeyboardButton(text="Chease-burger", callback_data="chease_burger")]
])

KartoshkaFri = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Mini-KartoshkaFri", callback_data="mini_kartoshka_fri"), InlineKeyboardButton(text="Katta-KartoshkaFri", callback_data="katta_kartoshka_fri")],
])

Ichimliklar = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Coka-Cola 0.5L", callback_data="coka-cola_0.5L"),InlineKeyboardButton(text="Mirinda 0.5L", callback_data="mirinda_0.5")],
    [InlineKeyboardButton(text="7up 0.5L", callback_data="7up_up")]
])

Combolar = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Burger Time Combo", callback_data="burger_time_combo"), InlineKeyboardButton(text="Lavash Time Combo", callback_data="lavash_time_combo")],
    [InlineKeyboardButton(text="Sub Time Combo", callback_data="sub_time_combo")]
])

Sub = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Mol-Go'shtli", callback_data="mol_go'shtli"), InlineKeyboardButton(text="Tovuq-Go'shtli", callback_data="tovuq_go'shtli")],
    [InlineKeyboardButton(text="Mol-Go'shtli-Pishloq", callback_data="kids_kombo_pishloq"), InlineKeyboardButton(text="ovuq-Go'shtli-Pishloq",callback_data="tovuq_go'shtli_pishloq")]
])

