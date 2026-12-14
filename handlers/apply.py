import re

from telegram import Update, ReplyKeyboardRemove
from telegram.ext import (
    CommandHandler,
    ContextTypes,
    ConversationHandler,
    MessageHandler,
    filters,
)

from config import ADMIN_ID
from database import add_application
from keyboards import get_menu

NAME, PHONE = range(2)

MENU_BUTTONS = {"Послуги", "Ціни", "Контакти", "Записатися", "Заявки"}


async def clean(context: ContextTypes.DEFAULT_TYPE):
    for message in context.user_data.pop("trash", []):
        try:
            await message.delete()
        except Exception:
            pass


async def apply_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    question = await update.message.reply_text(
        "Як вас звати? (Щоб скасувати запис, надішліть /cancel)",
        reply_markup=ReplyKeyboardRemove(),
    )
    context.user_data["trash"] = [update.message, question]
    return NAME


async def get_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = update.message.text.strip()
    context.user_data["trash"].append(update.message)

    if name in MENU_BUTTONS or len(name) < 2 or len(name) > 50:
        warning = await update.message.reply_text(
            "Будь ласка, напишіть ваше ім'я текстом, а не кнопкою меню."
        )
        context.user_data["trash"].append(warning)
        return NAME

    context.user_data["name"] = name
    question = await update.message.reply_text("Напишіть ваш телефон:")
    context.user_data["trash"].append(question)
    return PHONE


async def get_phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    phone = update.message.text.strip()
    context.user_data["trash"].append(update.message)

    digits = re.sub(r"\D", "", phone)
    if len(digits) < 10 or len(digits) > 15:
        warning = await update.message.reply_text(
            "Введіть номер телефону цифрами, наприклад +380501234567."
        )
        context.user_data["trash"].append(warning)
        return PHONE

    name = context.user_data["name"]
    add_application(name, phone)

    menu = get_menu(update.effective_user.id)

    try:
        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=f"Нова заявка!\nІм'я: {name}\nТелефон: {phone}",
        )
    except Exception as error:
        print("Не вдалося надіслати заявку власнику:", error)
        await clean(context)
        await update.message.reply_text(
            "Не вдалося надіслати заявку. Спробуйте пізніше.",
            reply_markup=menu,
        )
        return ConversationHandler.END

    await clean(context)
    await update.message.reply_text(
        "Дякуємо! Ми зв'яжемося з вами.",
        reply_markup=menu,
    )
    return ConversationHandler.END


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.setdefault("trash", []).append(update.message)
    await clean(context)
    await update.message.reply_text(
        "Запис скасовано.",
        reply_markup=get_menu(update.effective_user.id),
    )
    return ConversationHandler.END


apply_dialog = ConversationHandler(
    entry_points=[MessageHandler(filters.Regex("^Записатися$"), apply_start)],
    states={
        NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_name)],
        PHONE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_phone)],
    },
    fallbacks=[CommandHandler("cancel", cancel)],
)