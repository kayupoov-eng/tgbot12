# Telegram Shop Bot

Telegram-бот для интернет-магазина с полным циклом покупок — от просмотра каталога до оформления заказов.

---

## Описание проекта

Бот позволяет пользователям:
- Просматривать каталог товаров по категориям  
- Добавлять товары в корзину и управлять ею  
- Оформлять заказы с указанием контактных данных  
- Администратору — управлять товарами, категориями и заказами  

---

## Используемые технологии

- Python 3.10+  
- Aiogram / Telebot  
- PostgreSQL  
- SQLAlchemy  

---

## Установка и запуск

1. Клонируйте репозиторий:
   ```bash
   git clone <repository-url>
   cd telegram_shop_bot
   ```

2. Создайте и активируйте виртуальное окружение:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # macOS/Linux
   .venv\Scripts\activate     # Windows
   ```

3. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

4. Создайте файл `.env` и добавьте в него:
   ```
   BOT_TOKEN=твой_токен_бота
   DATABASE_URL=postgresql://user:password@localhost:5432/shop_db
   ADMINS=123456789,987654321
   ```

5. Запустите бота:
   ```bash
   python main.py
   ```

---

## Структура проекта

```
telegram_shop_bot/
│
├── main.py              # Точка входа
├── config.py            # Конфигурация и настройки
├── database/            # Модели и подключение к базе данных
├── handlers/            # Обработчики команд и сообщений
├── keyboards/           # Inline и Reply клавиатуры
├── services/            # Логика корзины, заказов и каталога
├── utils/               # Вспомогательные функции
└── requirements.txt     # Список зависимостей
```

---

## Лицензия

Проект распространяется под лицензией MIT.
