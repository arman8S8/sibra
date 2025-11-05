from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from datetime import datetime
import jdatetime

# ====== توکن بات ======
TOKEN = "8446005497:AAFcpwhNun3V_OXcPHeNFu5ycwad7HrApFA"  # ← توکن خودت

# ====== دستور /start ======
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["📅 تاریخ"]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text(
        "سلام! 👋\nبرای دریافت تاریخ امروز، دکمه یا پیام زیر را ارسال کنید:",
        reply_markup=reply_markup
    )

# ====== پاسخ فقط به پیام 'تاریخ' ======
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message and update.message.text:
        text = update.message.text.strip().lower()  # حذف فاصله اضافی و حساس نبودن به حروف

        if text == "تاریخ":
            # تاریخ میلادی
            now_g = datetime.now()
            gregorian_date = now_g.strftime("%Y-%m-%d")

            # تاریخ شمسی
            now_j = jdatetime.datetime.now()
            jalali_date = now_j.strftime("%Y/%m/%d")

            await update.message.reply_text(
                f"📅 تاریخ امروز:\n"
                f"میلادی: {gregorian_date}\n"
                f"شمسی: {jalali_date}"
            )

# ====== اجرای بات ======
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    # MessageHandler فقط برای متن و بدون پاسخ به دستورات دیگر
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("✅ Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
