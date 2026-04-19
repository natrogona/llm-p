## Описание проекта: 
Cерверное приложение на FastAPI, предоставляющее защищённый API для взаимодействия с большой языковой моделью (LLM) через сервис OpenRouter. В рамках проекта реализована JWT-аутентификация, хранение данных в SQLite и разделена ответственность между слоями приложения.

Проект выполнила студентка НИЯУ МИФИ Рогозенко Наталья (номер зачетной книжки - М2551085).

### Инструкция по установке, настройке и запуску проекта через uv:

#### 1. Установка: 
    pip install uv
#### 2. Инициализация проекта:
    uv init
#### 3. Создание виртуального окружения:
    uv venv 
    source .venv/bin/activate 

#### 4. Установка зависимостей:
    uv pip install -r <(uv pip compile pyproject.toml)
#### 5. Настройка
Необходимо создать файл '.env' в корне проекта:

    APP_NAME=llm-p
    ENV=local
    JWT_SECRET=change_me_super_secret
    JWT_ALG=HS256
    ACCESS_TOKEN_EXPIRE_MINUTES=60
    SQLITE_PATH=./app.db
    OPENROUTER_API_KEY=your_key_here
    OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
    OPENROUTER_MODEL=meta-llama/llama-3.1-8b-instruct:free
    OPENROUTER_SITE_URL=https://example.com
    OPENROUTER_APP_NAME=llm-fastapi-openrouter

Далее - получаем API ключ на openrouter.ai и вставляем в OPENROUTER_API_KEY.

#### 6. Запуск
    uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

Swagger UI: 
http://localhost:8000/docs

### Работа эндпоинтов

#### Регистрация пользователя (POST):

![alt text](screenshot/registration.jpeg)

#### Логин и получение JWT

![alt text](screenshot/registration.jpeg)

#### Авторизация через Swagger

![alt text](screenshot/authorization.jpeg)
![alt text](screenshot/authorization2.jpeg)

#### Вызов POST/chat

![alt text](screenshot/chat_with_llm.jpeg)

#### История запросов

![alt text](screenshot/history.jpeg)

#### Удаление истории

![alt text](screenshot/delete_history.jpeg)


