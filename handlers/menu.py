from telegram import Update
from telegram.ext import ContextTypes

from keyboards import get_menu


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Вітаємо! Оберіть пункт меню:",
        reply_markup=get_menu(update.effective_user.id),
    )


async def my_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Ваш ID: {update.effective_user.id}")


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "Послуги":
        answer = "Наші послуги: стрижка, фарбування, манікюр."
    elif text == "Ціни":
        answer = "Стрижка - 500 грн, фарбування - 1500 грн, манікюр - 700 грн."
    elif text == "Контакти":
        answer = "Телефон: +380 00 000 00 00. Адреса: вул. Прикладна, 1."
    else:
        answer = "Будь ласка, оберіть пункт меню кнопками."

    await update.message.reply_text(answer)