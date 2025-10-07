# -*- coding: utf-8 -*-
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# 🔑 Reemplaza este token con el tuyo de @BotFather
TOKEN = "8406287053:AAGDq7Hn6oT5CqppUnxo3zANIHXfUSDO3JY"

# --- Comando /start ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🛍️ MENU", callback_data='menu')],
        [InlineKeyboardButton("ℹ️ Ayuda", callback_data='ayuda')],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "👋 ¡Hola! Bienvenido a mi bot.\n\nElige una opción:",
        reply_markup=reply_markup
    )

# --- Mostrar menú de productos ---
async def mostrar_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    productos = [
        ("🍕 Pizza", "8.50€"),
        ("🍔 Hamburguesa", "7.00€"),
        ("🥤 Refresco", "2.00€"),
        ("🍟 Papas fritas", "3.00€"),
    ]

    texto = "📋 *Menú de Productos*\n\n"
    for nombre, precio in productos:
        texto += f"{nombre} — {precio}\n"

    texto += "\n¿Deseas pedir algo?"

    keyboard = [
        [InlineKeyboardButton("⬅️ Volver al inicio", callback_data='inicio')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await query.edit_message_text(
        text=texto,
        reply_markup=reply_markup,
        parse_mode="Markdown"
    )

# --- Mostrar ayuda ---
async def mostrar_ayuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    texto = "ℹ️ *Ayuda*\n\nUsa el botón MENU para ver los productos disponibles."
    keyboard = [
        [InlineKeyboardButton("⬅️ Volver al inicio", callback_data='inicio')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(text=texto, reply_markup=reply_markup, parse_mode="Markdown")

# --- Volver al inicio ---
async def volver_inicio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    keyboard = [
        [InlineKeyboardButton("🛍️ MENU", callback_data='menu')],
        [InlineKeyboardButton("ℹ️ Ayuda", callback_data='ayuda')],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text("🏠 Has vuelto al inicio. Elige una opción:", reply_markup=reply_markup)

# --- Main ---
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(mostrar_menu, pattern="menu"))
    app.add_handler(CallbackQueryHandler(mostrar_ayuda, pattern="ayuda"))
    app.add_handler(CallbackQueryHandler(volver_inicio, pattern="inicio"))

    print("🤖 Bot corriendo...")
    app.run_polling()

if __name__ == "__main__":
    main()
