# EDS Updater API

FastAPI приложение для загрузки конфигурационного файла и запуска bash-скрипта на сервере.  
Работает в Docker и локально.  

---

## Функционал
- Все доступные ручки по адресу `/docs`
- Загрузка одного файла в папку `uploads/` через `/api/upload`
- Запуск скрипта `scripts/run.sh` через `/api/run-script`
- Защита через секретный токен (`Authorization: Bearer <SECRET_TOKEN>`)

## Основной запуск

1. Установить корректный токен в .env
```.env
SECRET_TOKEN=...
```

2. Поменять порт в docker-compose.yml
```
ports:
    - 8000:8000
```

3. Загрузить скрипт обработки ЭЦП в scripts/run.sh

4. Сборка образа и запуск контейнера на сервере
```bash
docker compose up -d --build
```

## Тестовый локальный запуск

в корневой папке
```bash
uvicorn app.main:app --reload
```