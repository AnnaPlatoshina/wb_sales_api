WB Sales API 🛍️
API для сбора и анализа данных о продажах Wildberries по продавцам, брендам и товарам.

📋 Возможности
✅ Асинхронная загрузка данных с Wildberries

✅ Нормализованная база данных (3NF)

✅ RESTful API endpoints

✅ Автоматическая документация (Swagger/ReDoc)

✅ Статистика по продажам и товарам

✅ Поддержка кэширования

🚀 Быстрый старт
Установка зависимостей
bash
pip install -r requirements.txt
Запуск приложения
bash
# Способ 1: Через PyCharm
# Правой кнопкой на main.py → Run

# Способ 2: Через терминал
uvicorn main:app --reload --host 0.0.0.0 --port 8000
Проверка работы
Откройте в браузере:

http://localhost:8000 - Главная страница

http://localhost:8000/docs - Документация Swagger

http://localhost:8000/redoc - Альтернативная документация

📊 API Endpoints
Основные методы
Метод	Endpoint	Описание
GET	/sellers/	Список всех продавцов
GET	/sellers/{seller_id}	Продажи конкретного продавца
GET	/products/	Все SKU в базе
GET	/category/{category_id}	Данные по категории
POST	/update/category/{category_id}	Обновить данные категории
GET	/stats/	Общая статистика
Примеры использования
bash
# Получить всех продавцов
curl http://localhost:8000/sellers/

# Получить продукты
curl http://localhost:8000/products/

# Обновить данные категории 123
curl -X POST http://localhost:8000/update/category/123

# Получить статистику по категории 123
curl http://localhost:8000/category/123

# Общая статистика
curl http://localhost:8000/stats/
🗃️ Структура базы данных
Таблицы (3NF нормализация)
sellers - Продавцы

brands - Бренды

products - Товары (SKU)

categories - Категории

sales - Продажи

Схема связей
text
sellers (1) ← (N) sales (N) → (1) products (N) → (1) brands
                                     ↓
                                     (1) categories
⚙️ Конфигурация
Создайте файл .env для настроек:

env
DATABASE_URL=sqlite:///./wb_sales.db
REDIS_URL=redis://localhost:6379
WB_API_BASE_URL=https://card.wb.ru/cards/v1/detail
🔧 Разработка
Структура проекта
text
wb_sales_api/
├── main.py              # Основное приложение
├── database.py          # Настройка базы данных
├── models.py           # Модели SQLAlchemy
├── schemas.py          # Pydantic схемы
├── crud.py             # CRUD операции
├── services.py         # Сервис загрузки данных
├── config.py           # Конфигурация
├── requirements.txt    # Зависимости
└── wb_sales.db        # База данных (создается автоматически)
Добавление новых endpoints
Добавьте метод в crud.py

Создайте схему в schemas.py

Добавьте route в main.py

🐛 Поиск и устранение неисправностей
Common Issues
Ошибка: ModuleNotFoundError

bash
# Переустановите зависимости
pip install -r requirements.txt
Порт 8000 занят

bash
# Запустите на другом порту
uvicorn main:app --reload --port 8001
Проблемы с базой данных

bash
# Удалите файл базы и перезапустите
rm wb_sales.db
Логирование
Приложение логирует все запросы и ошибки в консоль.

📈 Примеры данных
Ответ /category/123
json
{
  "category_id": 123,
  "sales_count": 150,
  "stats": {
    "total_sales": 1000,
    "total_revenue": 500000.50,
    "avg_price": 500.00,
    "products_count": 50
  }
}
Ответ /sellers/
json
[
  {
    "id": 1,
    "name": "Seller_Name",
    "created_at": "2024-01-15T10:30:00"
  }
]
🔮 Планы развития
Кэширование запросов

Авторизация и аутентификация

Пагинация результатов

Фильтрация и сортировка

Экспорт данных в CSV/Excel

Дашборд статистики

📄 Лицензия
MIT License - можно свободно использовать и модифицировать.

🤝 Поддержка
При возникновении проблем:

Проверьте логи в консоли

Убедитесь что все зависимости установлены

Проверьте доступность порта 8000