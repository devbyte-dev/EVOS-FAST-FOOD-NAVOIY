import asyncio
import logging
import sys
from os import getenv

from aiogram import Bot, Dispatcher, html, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
import buttons
from dotenv import load_dotenv

load_dotenv()
TOKEN = getenv("BOT_TOKEN")

dp = Dispatcher()

orders = []

@dp.message(F.text == "Savat(Buyurtmalaringiz)")
async def get_orders(message:Message):
    text = "Buyurtmalaringiz🍔🍟:  \n"
    for i,o in enumerate(orders, start=1):
        text += f" {i}) {o['order']}"
    await message.answer(text=text)

@dp.callback_query(F.data)
async def get_call_data(call: CallbackQuery):
    order_text = call.data
    orders.append({
        "order": order_text
    })
    await call.message.answer(f"Buyurtmangiz qabul qilindi {call.data}")



@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer_photo(photo="https://play-lh.googleusercontent.com/DSMaDa_2NxxSE175VHC9aI63oyYmYd1OeGsGAdQu5QoHZJZfaXyZy96FLEBUV3p8kw=w526-h296-rw" ,caption="Assalomu Aleykum!,\n'EVOS FAST-FOODga hush kelibsiz bizda siz sifatlii FAST-FOODni topa olasiz!!!\nMarhamt buyurtma qiling va buyurtmangizni uzoqi bilan 15 DAQIQADA yetkazib beramiz!!!\nYETKAZIB BERISH MUTLAQO BE PUL!\nIltimos buyurtma qilish uchun /evos ni bosing!")

@dp.message(Command("evos"))
async def command_food(message: Message):
    await message.answer_photo(photo="https://avatars.mds.yandex.net/get-altay/10636707/2a0000018adb1fe859f943806a65b4d1e604/XXL_height",caption="Marhamat tugmalar orqali buyurtma qiling!☺️", reply_markup=buttons.menuBtn)

@dp.message(F.text)
async def get_lavash(message: Message):
    if message.text == "Lavashlar":
        await message.answer_photo(photo="https://16a9564f-f8ec-42ba-a998-3027aa809e50.selstorage.ru/evos/72611/30864/images/items/02b0e854219221a0c7c0213ffdbb4bea.PNG", reply_markup=buttons.Lavashlar)
    elif message.text == "Burgerlar":
        await message.answer_photo(photo="https://16a9564f-f8ec-42ba-a998-3027aa809e50.selstorage.ru/evos/72611/30864/images/items/862c001ac9959913b15e40edf5b0aa08.PNG", reply_markup=buttons.Burgerlar)
    elif  message.text == "Hod_Dog":
        await message.answer_photo(photo="https://16a9564f-f8ec-42ba-a998-3027aa809e50.selstorage.ru/evos/72611/30864/images/items/2dfd5c2a900e9b97aacc257b1c0470b1.PNG", reply_markup=buttons.Hod_Dog)
   
    elif message.text == "KartoshkaFri":
        await message.answer_photo(photo="https://16a9564f-f8ec-42ba-a998-3027aa809e50.selstorage.ru/evos/72611/30864/images/items/0b82ec365ea96354f59e6df268c3ca93.PNG", reply_markup=buttons.KartoshkaFri)

    elif message.text == "Ichimliklar":
        await message.answer_photo(photo="https://16a9564f-f8ec-42ba-a998-3027aa809e50.selstorage.ru/evos/72611/30864/images/items/6c746d56f27a7836e3008131f63205be.PNG", reply_markup=buttons.Ichimliklar)

    elif message.text == "Combolar":
        await message.answer_photo(photo="https://16a9564f-f8ec-42ba-a998-3027aa809e50.selstorage.ru/evos/72611/30864/images/items/57d99f139d4310386807f9aed28de4fa.PNG", reply_markup=buttons.Combolar)
    
    elif message.text == "Sub":
        await message.answer_photo(photo="https://16a9564f-f8ec-42ba-a998-3027aa809e50.selstorage.ru/evos/72611/30864/images/items/5b5f04b993d000e340a40bbf75b1a660.PNG", reply_markup=buttons.Sub)
    
    



#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
async def main() -> None:
    # Initialize Bot instance with default bot properties which will be passed to all API calls
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    # And the run events dispatching
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())