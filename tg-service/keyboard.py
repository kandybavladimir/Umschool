from aiogram.utils.keyboard import ReplyKeyboardBuilder


def get_registration_keyboard():
    builder = ReplyKeyboardBuilder()
    builder.button(text=f"Зарегистрироваться")
    builder.button(text=f"Не сейчас")
    return builder


def get_score_keyboard():
    builder = ReplyKeyboardBuilder()
    builder.button(text=f"Посмотреть сохраненные результаты")
    builder.button(text=f"Обновить сохраненные результаты")
    builder.button(text=f"Добавить результаты")
    return builder
