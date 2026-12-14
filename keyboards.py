from telegram import ReplyKeyboardMarkup

from config import ADMIN_ID

MENU = ReplyKeyboardMarkup(
    [["Послуги", "Ціни"], ["Контакти", "Записатися"]],
    resize_keyboard=True,
)

ADMIN_MENU = ReplyKeyboardMarkup(
    [["Послуги", "Ціни"], ["Контакти", "Записатися"], ["Заявки"]],
    resize_keyboard=True,
)


def get_menu(user_id):
    if user_id == ADMIN_ID:
        return ADMIN_MENU
    return MENU