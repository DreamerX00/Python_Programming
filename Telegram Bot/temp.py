import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# Replace 'YOUR_BOT_API_TOKEN' with your actual bot token
API_TOKEN = '7157349531:AAGgQ7YGUXpDrUOtQTbcK3Gkw-s6QQUEB5U'

# Set up logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message:
        chat_id = update.message.chat_id
        logger.info(f"Received /start command from chat_id: {chat_id}")
        await update.message.reply_text('Send a message here to get the chat ID.')

async def get_chat_id(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message:
        chat_id = update.message.chat_id
        logger.info(f"Received /get_chat_id command from chat_id: {chat_id}")
        await update.message.reply_text(f'The chat ID is: {chat_id}')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message:
        # Get chat ID
        chat_id = update.message.chat_id
        # Get user info
        user_id = update.message.from_user.id if update.message.from_user else 'Unknown'
        user_name = update.message.from_user.full_name if update.message.from_user else 'Unknown'
        
        logger.info(f"Received a message from chat_id: {chat_id}, user_id: {user_id}, user_name: {user_name}: {update.message.text}")

        if update.message.text:
            await update.message.reply_text(f'You sent: {update.message.text}')
    else:
        logger.info(f"Received an update of type: {type(update)}")

def main() -> None:
    # Create the ApplicationBuilder and pass it your bot's token
    application = ApplicationBuilder().token(API_TOKEN).build()

    # Register command handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("get_chat_id", get_chat_id))
    
    # Register message handler
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Start the bot
    application.run_polling()

if __name__ == '__main__':
    main()
