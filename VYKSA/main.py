from aiogram import types, Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.context import FSMContext
from aiogram.filters import Command
from aiogram import BaseMiddleware
import asyncio
from datetime import datetime
from aiogram import F
# Твои модули
from credits import token, moderation_chat_id
from helpers import *
from data import *

# Создание бота и диспетчера
bot = Bot(token=token, parse_mode="HTML")
storage = MemoryStorage()
dp = Dispatcher(storage=storage)


@dp.message(Command("start"))
async def start(message: types.Message, state: FSMContext):
    await message.reply('Добро пожаловать в бот Признания Выкса! Вы можете прислать сюда свою новость для того, чтобы предложить ее к публикации! Не чаще чем раз в час!')


@dp.message(F.photo)
async def handle_photo_caption(message: types.Message, state: FSMContext):
    id = all_id()
    if not message.chat.id in id:
        time_user = check_time()
        add_data(message.chat.id, message.chat.first_name, message.chat.last_name, time_user)
        if message.caption:
            try:
                await bot.forward_message(
                    chat_id=moderation_chat_id,
                    from_chat_id=message.chat.id,
                    message_id=message.message_id)
            except Exception as e:
                await message.answer(f"Ошибка при пересылке: {e}")
        else:
            await message.answer('Ошибка! <b>Добавьте подпись под фото.</b>')
    else:
        time_user = check_time()
        time_db = all_time(message.chat.id)
        time_user_datetime = datetime.strptime("1900-01-01 " + time_user, "%Y-%m-%d %H:%M:%S")
        time_db_datetime = datetime.strptime("1900-01-01 " + time_db, "%Y-%m-%d %H:%M:%S")
        minus = time_user_datetime - time_db_datetime
        if minus.total_seconds() >= 3600:
            upd_time(time_user, message.chat.id)
            if message.caption:
                try:
                    await bot.forward_message(
                        chat_id=moderation_chat_id,
                        from_chat_id=message.chat.id,
                        message_id=message.message_id)
                except Exception as e:
                    await message.answer(f"Ошибка при пересылке: {e}")
            else:
                await message.answer('Ошибка! <b>Добавьте подпись под фото.</b>')
        else:
            await message.answer('<b>Вы не можете отправить сообщение, так как 1 час ещё не прошёл!</b>')


@dp.message(F.video)
async def handle_photo_caption(message: types.Message, state: FSMContext):
    id = all_id()
    if not message.chat.id in id:
        time_user = check_time()
        add_data(message.chat.id, message.chat.first_name, message.chat.last_name, time_user)
        if message.caption:
            try:
                await bot.forward_message(
                    chat_id=moderation_chat_id,
                    from_chat_id=message.chat.id,
                    message_id=message.message_id)
            except Exception as e:
                await message.answer(f"Ошибка при пересылке: {e}")
        else:
            await message.answer('Ошибка! <b>Добавьте подпись под видео.</b>')
    else:
        time_user = check_time()
        time_db = all_time(message.chat.id)
        time_user_datetime = datetime.strptime("1900-01-01 " + time_user, "%Y-%m-%d %H:%M:%S")
        time_db_datetime = datetime.strptime("1900-01-01 " + time_db, "%Y-%m-%d %H:%M:%S")
        minus = time_user_datetime - time_db_datetime
        if minus.total_seconds() >= 3600:
            upd_time(time_user, message.chat.id)
            if message.caption:
                try:
                    await bot.forward_message(
                        chat_id=moderation_chat_id,
                        from_chat_id=message.chat.id,
                        message_id=message.message_id)
                except Exception as e:
                    await message.answer(f"Ошибка при пересылке: {e}")
            else:
                await message.answer('Ошибка! <b>Добавьте подпись под видео.</b>')
        else:
            await message.answer('<b>Вы не можете отправить сообщение, так как 1 час ещё не прошёл!</b>')


@dp.message(F.animation)
async def handle_photo_caption(message: types.Message, state: FSMContext):
    id = all_id()
    if not message.chat.id in id:
        time_user = check_time()
        add_data(message.chat.id, message.chat.first_name, message.chat.last_name, time_user)
        if message.caption:
            try:
                await bot.forward_message(
                    chat_id=moderation_chat_id,
                    from_chat_id=message.chat.id,
                    message_id=message.message_id)
            except Exception as e:
                await message.answer(f"Ошибка при пересылке: {e}")
        else:
            await message.answer('Ошибка! <b>Добавьте подпись под GIF-анимацией.</b>')
    else:
        time_user = check_time()
        time_db = all_time(message.chat.id)
        time_user_datetime = datetime.strptime("1900-01-01 " + time_user, "%Y-%m-%d %H:%M:%S")
        time_db_datetime = datetime.strptime("1900-01-01 " + time_db, "%Y-%m-%d %H:%M:%S")
        minus = time_user_datetime - time_db_datetime
        if minus.total_seconds() >= 3600:
            upd_time(time_user, message.chat.id)
            if message.caption:
                try:
                    await bot.forward_message(
                        chat_id=moderation_chat_id,
                        from_chat_id=message.chat.id,
                        message_id=message.message_id)
                except Exception as e:
                    await message.answer(f"Ошибка при пересылке: {e}")
            else:
                await message.answer('Ошибка! <b>Добавьте подпись под GIF-анимацией.</b>')
        else:
            await message.answer('<b>Вы не можете отправить сообщение, так как 1 час ещё не прошёл!</b>')


@dp.message(F.text)
async def handle_photo_caption(message: types.Message, state: FSMContext):
    id = all_id()
    if not message.chat.id in id:
        time_user = check_time()
        add_data(message.chat.id, message.chat.first_name, message.chat.last_name, time_user)
        try:
            await bot.forward_message(
                chat_id=moderation_chat_id,
                from_chat_id=message.chat.id,
                message_id=message.message_id)
        except Exception as e:
            await message.answer(f"Ошибка при пересылке: {e}")
    else:
        time_user = check_time()
        time_db = all_time(message.chat.id)
        time_user_datetime = datetime.strptime("1900-01-01 " + time_user, "%Y-%m-%d %H:%M:%S")
        time_db_datetime = datetime.strptime("1900-01-01 " + time_db, "%Y-%m-%d %H:%M:%S")
        minus = time_user_datetime - time_db_datetime
        if minus.total_seconds() >= 3600:
            upd_time(time_user, message.chat.id)
            try:
                await bot.forward_message(
                    chat_id=moderation_chat_id,
                    from_chat_id=message.chat.id,
                    message_id=message.message_id)
            except Exception as e:
                await message.answer(f"Ошибка при пересылке: {e}")
        else:
            await message.answer('<b>Вы не можете отправить сообщение, так как 1 час ещё не прошёл!</b>')


# Запуск бота
if __name__ == '__main__':
    asyncio.run(dp.start_polling(bot, skip_updates=True))