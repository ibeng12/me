import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackQueryHandler, ConversationHandler

# Enable logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# Define states for conversation handler
MAIN_MENU, SUB_MENU = range(2)

# Start command handler
def start(update, context):
    keyboard = [[InlineKeyboardButton("Option 1", callback_data='1'), InlineKeyboardButton("Option 2", callback_data='2')]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    update.message.reply_text('Welcome to the bot! Please choose an option:', reply_markup=reply_markup)
    return MAIN_MENU

# Handle callbacks from inline buttons
def button(update, context):
    query = update.callback_query
    query.answer()
    if query.data == '1':
        query.edit_message_text(text="You selected Option 1.")
        return ConversationHandler.END
    elif query.data == '2':
        query.edit_message_text(text="You selected Option 2.")
        return ConversationHandler.END

# Create the main Telegram bot function
def main():
    updater = Updater('YOUR_TOKEN', use_context=True)
    dp = updater.dispatcher
  
    # Add command handlers
    dp.add_handler(CommandHandler('start', start))
    
    # Add conversation handler with the states
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler('start', start)],
        states={
            MAIN_MENU: [CallbackQueryHandler(button)],
        },
        fallbacks=[],
    )
    dp.add_handler(conv_handler)
    
    # Start the Bot
    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()
