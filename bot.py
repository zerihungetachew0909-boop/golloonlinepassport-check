from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import pdfplumber
import os

TOKEN = "8052976481:AAF1C60-gOQvgN0QCLttAbVVOyPMP0Hj0XI"

saved_text = ""

# 📄 PDF fudhachuu
async def handle_pdf(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global saved_text

    document = update.message.document

    if not document.file_name.endswith(".pdf"):
        await update.message.reply_text("❌ Maaloo PDF qofa naaf ergi")
        return

    file = await document.get_file()
    file_path = "file.pdf"
    await file.download_to_drive(file_path)

    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            content = page.extract_text()
            if content:
                text += content + "\n"

    saved_text = text

    await update.message.reply_text("✅ PDF sirriitti fudhatame! Amma maqaa barreessi")

    os.remove(file_path)


# 🔍 Maqaa barbaaduu
async def search_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global saved_text

    if not saved_text:
        await update.message.reply_text("❌ Dura PDF ergi")
        return

    query = update.message.text.lower()

    if query in saved_text.lower():
        await update.message.reply_text(
            f"✅ {update.message.text} Passportiin Kessaan tarree keessatti argameera"
        )
    else:
        await update.message.reply_text("❌ Passportiin Kessaan Hin argamne")


# 🚀 Bot jalqabsiisuu
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.Document.PDF, handle_pdf))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, search_name))

print("Bot running...")
app.run_polling()