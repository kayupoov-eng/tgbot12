import logging

# Настройки бота
BOT_TOKEN = "8281646336:AAHN1wTz3pCvRiXfbiTE_YXH6UGOdCWxHGI"
DATABASE_URL = "sqlite:///shop.db"

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

print("✅ Конфигурация загружена. База данных: SQLite")