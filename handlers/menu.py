from telegram import Update
from telegram.ext import ContextTypes

from keyboards import get_menu


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Здравствуйте! Выберите пункт меню:",
        reply_markup=get_menu(update.effective_user.id),
    )


async def my_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Ваш ID: {update.effective_user.id}")


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "Услуги":
        answer = "Наши услуги: мойка кузова, полировка, химчистка салона."
    elif text == "Цены":
        answer = "Мойка кузова - 1500, полировка - 1200, химчистка салона - 11000."
    elif text == "Контакты":
        answer = "Телефон: +380 99 999 99 99. Адрес: ул. Новоукраиская, 1."
    else:
        answer = "Пожалуйста, выберите пункт меню кнопками."

    await update.message.reply_text(answer)