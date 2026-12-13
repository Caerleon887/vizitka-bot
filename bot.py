from telegram.ext import Application, CommandHandler, MessageHandler, filters

from config import TOKEN
from database import create_database
from handlers.admin import show_applications
from handlers.apply import apply_dialog
from handlers.menu import handle_text, my_id, start


def main():
    create_database()

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("id", my_id))
    app.add_handler(CommandHandler("applications", show_applications))
    app.add_handler(apply_dialog)
    app.add_handler(MessageHandler(filters.Regex("^Заявки$"), show_applications))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    app.run_polling()


main()