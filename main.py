import logging
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters

from config import BOT_TOKEN, logger
from database.db_session import create_tables
from handlers.start import start, help_command, echo
from handlers.catalog import show_categories, button_handler


def main():
    """Запуск бота"""
    try:
        # Создание таблиц БД
        create_tables()
        logger.info("Database tables created successfully")

        # Создание приложения
        application = Application.builder().token(BOT_TOKEN).build()

        # Обработчики команд
        application.add_handler(CommandHandler("start", start))
        application.add_handler(CommandHandler("help", help_command))
        application.add_handler(CommandHandler("catalog", show_categories))

        # Обработчики callback-запросов (inline кнопки)
        application.add_handler(CallbackQueryHandler(button_handler, pattern="^category_"))

        # Обработчики сообщений
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

        logger.info("Bot started successfully")
        print("🤖 Бот запущен! Найди его в Telegram и отправь /start")
        application.run_polling()

    except Exception as e:
        logger.error(f"Error starting bot: {e}")
        print(f"❌ Ошибка запуска: {e}")


if __name__ == '__main__':
    main()
