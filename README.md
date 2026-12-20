# NASA Image Scraper

Веб-приложение на Flask, которое автоматически загружает свежие снимки NASA и отображает их в галерее.  
A Flask web app that automatically fetches fresh NASA imagery and displays it in a gallery.

![Preview](docs/preview.png)

## ✨ Возможности / Features

- 🚀 **Curiosity, Perseverance** — последние raw-снимки с марсоходов (NASA Raw Images API)
- 🔭 **Deep Space** — снимки телескопа Hubble (NASA Image Library)
- 🪐 **Solar System** — снимки Сатурна (NASA Image Library)
- 🔄 Фоновый загрузчик каждые 4 часа, докачивает только новые изображения
- 🧹 Автоочистка: хранится не более 200 фото в каждой папке
- 🌐 Обход региональных блокировок через пул прокси-серверов
- 🐳 Docker + docker-compose, часовой пояс Europe/Moscow
- 📱 Адаптивный интерфейс с мобильным меню
- 📦 Атомарная запись файлов (.tmp -> os.replace) — битые картинки не попадают на сайт

## 🧱 Архитектура

    App_Mars.py     — Flask: роуты и сортировка фото (новые сверху)
    get_images.py   — главный цикл загрузки (дирижёр)
    nasa_api.py     — запросы к API NASA, возвращает список (id, url)
    utils.py        — скачивание картинок через прокси + очистка старых
    proxies.py      — списки прокси для API и изображений
    config.py       — пути, константы, проверка API-ключа
    templates/      — HTML-шаблоны (Jinja2)
    static/         — CSS, JS, фоны, загруженные изображения

Страницы приложения:

| URL | Содержимое |
|-----|------------|
| `/` | Главная с описанием |
| `/curiosity` | Фото марсохода Curiosity |
| `/perseverance` | Фото марсохода Perseverance |
| `/deep-space` | Deep Space (Hubble) |
| `/solar-system` | Solar System (Saturn) |

## 🚀 Быстрый старт (Docker)

1. Скопируйте шаблон окружения и укажите свой API-ключ с https://api.nasa.gov:

    cp .env.example .env

Содержимое `.env`:

    NASA_API_KEY=your_api_key_here
    FLASK_DEBUG=1

2. Соберите и запустите контейнер:

    docker-compose up -d --build

3. Откройте приложение: http://localhost:5001

Полезные команды:

    # Логи в реальном времени
    docker logs -f mars_app

    # Остановить
    docker-compose down

    # Пересобрать после изменения кода
    docker-compose up -d --build

## 🐍 Локальный запуск (без Docker)

    python -m venv venv

    # Windows
    venv\Scripts\activate
    # Linux / macOS
    source venv/bin/activate

    pip install -r requirements.txt
    python App_Mars.py

Приложение будет доступно на http://127.0.0.1:5001.

## ⚙️ Настройки

- **Лимит фото на папку** — `MAX_IMAGES_PER_FOLDER` в `utils.py` (по умолчанию 200)
- **Количество записей у NASA** — параметр `num` в `nasa_api.py` (сейчас 40)
- **Таймауты скачивания** — `timeout=(15, 30)` в `utils.py`
- **Темы для космоса** — `"hubble"` и `"saturn"` в `get_images.py`
- **Интервал обновления** — `time.sleep(14400)` (4 часа) в `get_images.py`
- **Часовой пояс** — `TZ=Europe/Moscow` в `docker-compose.yml`

## 🔐 Безопасность

- API-ключ хранится только в `.env` и не коммитится в репозиторий
- В репозиторий не попадают скачанные фото и виртуальные окружения
- Файлы записываются атомарно (временный `.tmp` -> `os.replace`)
- В Docker ограничен размер логов (`max-size: 10m`, `max-file: 3`)

## 🗂️ Структура проекта

    .
    ├── App_Mars.py
    ├── config.py
    ├── get_images.py
    ├── nasa_api.py
    ├── proxies.py
    ├── utils.py
    ├── requirements.txt
    ├── Dockerfile
    ├── docker-compose.yml
    ├── .dockerignore
    ├── .gitignore
    ├── .env.example
    ├── LICENSE
    ├── README.md
    ├── templates/
    │   ├── base.html
    │   ├── index.html
    │   ├── curiosity.html
    │   ├── perseverance.html
    │   ├── deep_space.html
    │   └── solar_system.html
    └── static/
        ├── css/
        ├── js/
        ├── img/
        ├── Curiosity/
        ├── Perseverance/
        ├── DeepSpace/
        └── SolarSystem/

## 📄 Лицензия / License

Проект распространяется под лицензией MIT — см. LICENSE.

## 🙏 Благодарности / Credits

- NASA Open APIs: https://api.nasa.gov
- NASA Image and Video Library: https://images.nasa.gov
- NASA Mars Raw Images: https://mars.nasa.gov/raw_images/