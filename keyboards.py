from telegram import ReplyKeyboardMarkup

from config import ADMIN_ID

MENU = ReplyKeyboardMarkup(
    [["Услуги", "Цены"], ["Контакты", "Записаться"]],
    resize_keyboard=True,
)

ADMIN_MENU = ReplyKeyboardMarkup(
    [["Услуги", "Цены"], ["Контакты", "Записаться"], ["Заявки"]],
    resize_keyboard=True,
)


def get_menu(user_id):
    if user_id == ADMIN_ID:
        return ADMIN_MENU
    return MENU