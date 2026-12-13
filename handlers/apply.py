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


async def clean(context: ContextTypes.DEFAULT_TYPE):
    for message in context.user_data.pop("trash", []):
        try:
            await message.delete()
        except Exception:
            pass


async def apply_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    question = await update.message.reply_text(
        "Как вас зовут?",
        reply_markup=ReplyKeyboardRemove(),
    )
    context.user_data["trash"] = [update.message, question]
    return NAME


async def get_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["name"] = update.message.text
    question = await update.message.reply_text("Напишите ваш телефон:")
    context.user_data["trash"] += [update.message, question]
    return PHONE


async def get_phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = context.user_data["name"]
    phone = update.message.text
    context.user_data["trash"].append(update.message)

    add_application(name, phone)

    menu = get_menu(update.effective_user.id)

    try:
        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=f"Новая заявка!\nИмя: {name}\nТелефон: {phone}",
        )
    except Exception as error:
        print("Не удалось отправить заявку владельцу:", error)
        await clean(context)
        await update.message.reply_text(
            "Не удалось отправить заявку. Попробуйте позже.",
            reply_markup=menu,
        )
        return ConversationHandler.END

    await clean(context)
    await update.message.reply_text(
        "Спасибо! Мы свяжемся с вами.",
        reply_markup=menu,
    )
    return ConversationHandler.END


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.setdefault("trash", []).append(update.message)
    await clean(context)
    await update.message.reply_text(
        "Запись отменена.",
        reply_markup=get_menu(update.effective_user.id),
    )
    return ConversationHandler.END


apply_dialog = ConversationHandler(
    entry_points=[MessageHandler(filters.Regex("^Записаться$"), apply_start)],
    states={
        NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_name)],
        PHONE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_phone)],
    },
    fallbacks=[CommandHandler("cancel", cancel)],
)