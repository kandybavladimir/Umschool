from aiogram import html, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

from keyboard import get_registration_keyboard, get_score_keyboard
from settings import Settings

from service import BotAPiService

settings = Settings()

dp = Dispatcher()


@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    """
    This handler receives messages with `/start` command
    """
    await message.answer(f"Привет, {html.bold(message.from_user.full_name)}!")
    user_social_site_id = message.from_user.id
    user = await BotAPiService(settings).get_user_by_social_site_id(user_social_site_id)
    if not user:
        keyboard = get_registration_keyboard()
        await message.answer(
            "Давай зарегистрируемся?", reply_markup=keyboard.as_markup()
        )
    else:
        keyboard = get_score_keyboard()
        await message.answer("Выберите действие", reply_markup=keyboard.as_markup())


@dp.message(lambda message: message.text in ["Зарегистрироваться", "Не сейчас"])
async def command_registration_handler(message: Message) -> None:
    """ """
    if message.text == "Зарегистрироваться":
        user_social_site_id = message.from_user.id
        first_name = message.from_user.first_name
        last_name = message.from_user.last_name
        await BotAPiService(settings).create_user_by_social_site_id(
            user_social_site_id, first_name, last_name
        )
        keyboard = get_score_keyboard()
        await message.answer("Отлично!", reply_markup=keyboard.as_markup())
    else:
        await message.answer("Жаль")


@dp.message(
    lambda message: message.text
    in [
        "Посмотреть сохраненные результаты",
        "Обновить сохраненные результаты",
        "Добавить результаты",
    ]
)
async def command_registration_handler(message: Message) -> None:
    """ """
    if message.text == "Посмотреть сохраненные результаты":
        user_social_site_id = message.from_user.id
        result = await BotAPiService(
            settings
        ).get_user_subjects_score_by_social_site_id(user_social_site_id)
        keyboard = get_score_keyboard()
        result_message = "\n".join(
            [f"{res['subject_name']} - {res['score']}" for res in result]
        )
        await message.answer(f"{result_message}", reply_markup=keyboard.as_markup())
    elif message.text == "Обновить сохраненные результаты":
        await message.answer("Жаль")
    elif message.text == "Добавить результаты":
        await message.answer("Жаль")
