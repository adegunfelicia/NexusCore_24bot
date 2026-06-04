import os
import sys
import logging
import hashlib
import secrets
import string
from datetime import datetime, timezone
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# 1. Logging Infrastructure optimized for Render Logs
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", 
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# 2. Extract Token From Render Environment Scope
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not TOKEN:
    logger.error("CRITICAL CONFIG ERROR: 'TELEGRAM_BOT_TOKEN' environment variable is empty or unreadable!")
    sys.exit("Missing TELEGRAM_BOT_TOKEN environment variable. Terminating execution.")

# Reusable custom menu markup
MAIN_MENU_KEYBOARD = [["/help", "/timestamp"], ["/password", "/system"]]
REPLY_MARKUP = ReplyKeyboardMarkup(MAIN_MENU_KEYBOARD, resize_keyboard=True)

# 3. Native Handler Modules
async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handles the initialization /start hook."""
    welcome = (
        "🤖 **Welcome to NexusCore Utility Box!**\n\n"
        "I am an isolated utility environment executing entirely on a dedicated Render background daemon. "
        "No telemetry, no external data brokers, 100% native execution.\n\n"
        "💡 **Core Toolkit Modules:**\n"
        "• Send a code block or line of text to instantly hash it using SHA-256.\n"
        "• Use `/timestamp` to translate system times.\n"
        "• Use `/password` to forge cryptographic keys on-demand.\n"
        "• Fire `/help` to see advanced processing switches."
    )
    await update.message.reply_text(welcome, parse_mode="Markdown", reply_markup=REPLY_MARKUP)

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Explains input logic parameters."""
    help_text = (
        "⚙️ **NexusCore Execution Mapping:**\n\n"
        "⚡ **Direct Command Flags:**\n"
        "• `/timestamp` — Returns current ISO-8601, UTC calendar time, and Unix epoch formats.\n"
        "• `/password` — Generates a high-entropy 16-character alphanumeric key.\n"
        "• `/system` — Displays container execution context metrics.\n\n"
        "🧪 **Text Stream Pipelines:**\n"
        "Send regular message text directly to the bot. It will instantly stream back string properties, text mutation options, and cryptographically sound hash metrics."
    )
    await update.message.reply_text(help_text, parse_mode="Markdown")

async def timestamp_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Calculates chronological units natively."""
    now = datetime.now(timezone.utc)
    epoch = int(now.timestamp())
    msg = (
        "🕒 **Chronological Core Unit Tracking**\n\n"
        f"• **ISO 8601 Standard:** `{now.isoformat()}`\n"
        f"• **Readable Format:** `{now.strftime('%A, %B %d, %Y - %H:%M:%S')} UTC`\n"
        f"• **Posix Unix Epoch:** `{epoch}`"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def password_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Assembles a high-entropy password using standard library secrets module."""
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    secure_pass = "".join(secrets.choice(alphabet) for _ in range(16))
    msg = (
        "🔑 **Cryptographic Token Generated**\n\n"
        f"||`{secure_pass}`||\n\n"
        "💡 *Tap/click the black bubble above to copy it safely to your clipboard.*"
    )
    await update.message.reply_text(msg, parse_mode="MarkdownV2")

async def system_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Diagnostics module tracking environment configuration."""
    msg = (
        "🖥️ **Runtime Platform Metrics**\n\n"
        f"• **Core Engine:** `Python {sys.version.split()[0]}`\n"
        "• **Environment Host:** `Render Core Linux OS`\n"
        "• **Worker Type:** `Continuous Long-Polling Background Worker`"
    )
    await update.message.reply_text(msg, parse_mode="Markdown")

async def text_processor_pipeline(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Intercepts standard string inputs to run transformations and hashing metrics."""
    input_string = update.message.text
    
    # Generate checksum metrics via built-in hashlib
    sha256_checksum = hashlib.sha256(input_string.encode('utf-8')).hexdigest()
    md5_checksum = hashlib.md5(input_string.encode('utf-8')).hexdigest()
    
    analysis = (
        "📊 **Data String Diagnostics**\n\n"
        f"• **String Length Matrix:** `{len(input_string)} characters`\n"
        f"• **Byte Volume:** `{len(input_string.encode('utf-8'))} bytes`\n\n"
        "🔠 **String Mutations:**\n"
        f"• **Upper Structural Variant:** `{input_string.upper()}`\n"
        f"• **Lower Structural Variant:** `{input_string.lower()}`\n\n"
        "🔐 **Cryptographic Checksums:**\n"
        f"• **SHA-256 Digest:**\n`{sha256_checksum}`\n"
        f"• **MD5 Digest:**\n`{md5_checksum}`"
    )
    await update.message.reply_text(analysis, parse_mode="Markdown")

def main():
    """Builds and orchestrates the worker thread loop."""
    logger.info("Assembling structural configuration components...")
    
    # Initialize the engine stack using the application layer architecture
    application = Application.builder().token(TOKEN).build()
    
    # Map execution routes
    application.add_handler(CommandHandler("start", start_cmd))
    application.add_handler(CommandHandler("help", help_cmd))
    application.add_handler(CommandHandler("timestamp", timestamp_cmd))
    application.add_handler(CommandHandler("password", password_cmd))
    application.add_handler(CommandHandler("system", system_cmd))
    
    # Filter incoming traffic pipelines to intercept alphanumeric streams
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_processor_pipeline))
    
    logger.info("Connecting long-polling engine. NexusCore operational.")
    
    # drop_pending_updates prevents backlog congestion from locking your background process down when deploying
    application.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
