import logging
from telegram.ext import Application, CommandHandler
from handlers.commands import start, help_command, calc_pnl, risk_reward, fibonacci, pip_value
from config import BOT_TOKEN, LOG_LEVEL

logging.basicConfig(level=LOG_LEVEL)

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    
    # Register handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("calc", calc_pnl))
    app.add_handler(CommandHandler("risk", risk_reward))
    app.add_handler(CommandHandler("fib", fibonacci))
    app.add_handler(CommandHandler("pipvalue", pip_value))
    
    # Start polling (no webhook needed)
    app.run_polling()

if __name__ == "__main__":
    main()
