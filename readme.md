# 🐍 Vchat Server (Backend)

Бэкенд-сервер на **Python** для мобильного мессенджера **Vchat**. Обеспечивает работу API для приложения на телефон, маршрутизацию сообщений в реальном времени и хранение данных.

![Python](https://shields.io)
![Server Status](https://shields.io)
![API](https://shields.io)
![Mobile Backend](https://shields.io)

---

## 🔥 Возможности сервера
* ⚡ **Real-time обмен:** мгновенная доставка сообщений, статусов «в сети» и «печатает» в мобильное приложение.
* 📱 **Mobile API:** оптимизированные REST/WebSocket эндпоинты для клиентов на Android / iOS.
* 🔐 **Безопасность:** регистрация, авторизация по токенам (JWT) и шифрование паролей.
* 🗄 **Работа с БД:** сохранение истории чатов, профилей пользователей и медиафайлов.

---

## 🛠 Стек технологий
* **Язык:** Python 3.x
* **Фреймворк / Сеть:** *(оставьте нужное: FastAPI / Flask / Django / aiohttp / websockets / socket)*
* **База данных:** *(оставьте нужное: SQLite / PostgreSQL / MongoDB / Redis)*

---

## 📡 Основные эндпоинты

| Метод | Эндпоинт | Назначение |
| :--- | :--- | :--- |
| `POST` | `/auth/register` | Регистрация аккаунта с телефона |
| `POST` | `/auth/login` | Вход и получение токена сессии |
| `GET` | `/chats/history` | Подгрузка истории переписки |
| `WS` | `/ws/{user_id}` | Сокет-соединение для приема/отправки сообщений |

---

## 🚀 Установка и запуск

1. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com
   cd Vchat-mail-server
   ```

2. **Создайте и активируйте виртуальное окружение:**
   ```bash
   python -m venv venv
   
   # Для Windows:
   venv\Scripts\activate
   
   # Для Linux / macOS:
   source venv/bin/activate
   ```

3. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Настройте переменные окружения (`.env`):**
   ```env
   HOST=0.0.0.0
   PORT=8000
   SECRET_KEY=your_secret_key
   DATABASE_URL=sqlite:///vchat.db
   ```

5. **Запустите сервер:**
   ```bash
   python main.py
   # или если используете FastAPI: uvicorn main:app --host 0.0.0.0 --port 8000
   ```

---

## 👨‍💻 Разработка
* **Backend:** [@vova-249](https://github.com)
* **Client:** Мобильное приложение Vchat

