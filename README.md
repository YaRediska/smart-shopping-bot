# Smart Shopping List — инструкции по запуску

## 1. Установка зависимостей Python (backend)

Перейдите в папку `backend` и установите зависимости из `requirements.txt`:

```bash
cd backend
pip install -r requirements.txt
```

Рекомендуется использовать виртуальное окружение:

```bash
cd backend
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/macOS:
# source venv/bin/activate
pip install -r requirements.txt
```

Перед запуском бота и API создайте файл `.env` из примера и заполните переменные:

```bash
copy .env.example .env
# Отредактируйте .env: BOT_TOKEN, AI_API_KEY, DB_URL, REDIS_URL
```

---

## 2. Установка зависимостей React (mini_app)

Перейдите в папку `mini_app` и установите npm-зависимости:

```bash
cd mini_app
npm install
```

---

## 3. Запуск проекта (два терминала)

Бот (Aiogram) и API (FastAPI) нужно запускать **одновременно в разных терминалах**.

### Терминал 1 — FastAPI

Запуск API-сервера для Mini App (порт 8000):

```bash
cd backend
uvicorn api.server:app --reload --host 0.0.0.0 --port 8000
```

Если вы находитесь в корне проекта и в `PYTHONPATH` добавлена папка `backend`:

```bash
cd backend
set PYTHONPATH=%CD%   # Windows
# или: export PYTHONPATH=.   # Linux/macOS
uvicorn api.server:app --reload --host 0.0.0.0 --port 8000
```

Проверка: откройте в браузере `http://localhost:8000/health` — должен вернуться `{"status":"ok"}`.

---

### Терминал 2 — Aiogram-бот

Запуск Telegram-бота (long polling):

```bash
cd backend
python -m bot.main
```

С виртуальным окружением:

```bash
cd backend
venv\Scripts\activate   # Windows
python -m bot.main
```

В `.env` должен быть указан действующий `BOT_TOKEN` от [@BotFather](https://t.me/BotFather).

---

### Опционально: Терминал 3 — Mini App (React) для разработки

Локальный фронтенд с горячей перезагрузкой:

```bash
cd mini_app
npm run dev
```

Откройте в браузере `http://localhost:5173`. Для проверки в Telegram Web App нужен публичный URL (например, через ngrok или деплой).

---

## Краткая шпаргалка

| Что запустить | Команда | Где запускать |
|---------------|---------|----------------|
| Зависимости Python | `pip install -r requirements.txt` | `backend/` |
| Зависимости React | `npm install` | `mini_app/` |
| FastAPI (API) | `uvicorn api.server:app --reload --host 0.0.0.0 --port 8000` | `backend/` |
| Aiogram (бот) | `python -m bot.main` | `backend/` |
| React (Mini App) | `npm run dev` | `mini_app/` |

---

## Публикация на GitHub

Репозиторий уже инициализирован (`.git` создан), в корне есть `.gitignore` (не коммитятся `venv`, `node_modules`, `.env` и т.д.).

### 1. Настройте Git (если ещё не настроено)

```bash
git config --global user.name "Ваше Имя"
git config --global user.email "your@email.com"
```

### 2. Сделайте первый коммит

```bash
git add -A
git commit -m "Initial commit: Smart Shopping Bot (Aiogram 3, FastAPI, React Mini App)"
```

### 3. Создайте репозиторий на GitHub

- Зайдите на [github.com](https://github.com) → **New repository**.
- Имя, например: `smart-shopping-bot`.
- **Не** создавайте README, .gitignore или лицензию — они уже есть локально.
- Нажмите **Create repository**.

### 4. Привяжите удалённый репозиторий и отправьте код

Подставьте вместо `YOUR_USERNAME` и `smart-shopping-bot` свои значения:

```bash
git remote add origin https://github.com/YOUR_USERNAME/smart-shopping-bot.git
git branch -M main
git push -u origin main
```

Если используете SSH:

```bash
git remote add origin git@github.com:YOUR_USERNAME/smart-shopping-bot.git
git branch -M main
git push -u origin main
```

После этого проект будет на GitHub.
