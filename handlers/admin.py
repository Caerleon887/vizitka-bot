from telegram import Update
from telegram.ext import ContextTypes

from config import ADMIN_ID
from database import get_applications


async def show_applications(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return

    applications = get_applications()

    if not applications:
        await update.message.reply_text("Заявок поки немає.")
        return

    lines = []
    for app_id, name, phone, created_at in applications:
        lines.append(f"№{app_id} | {created_at}\n{name}, {phone}")

    await update.message.reply_text("\n\n".join(lines))