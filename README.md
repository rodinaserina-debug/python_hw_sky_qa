# python_hw_sky_qa
Репозиторий для домашних заданий по курсу SkyPro "Автоматизация тестирования Python"

## Запуск тестов

1. Установите зависимости:
   pip install -r requirements.txt

2. Создайте файл `.env` в корне проекта и заполните:
   - `LOGIN` — email учётной записи YouGile
   - `PASSWORD` — пароль учётной записи

3. Запустите тесты:
   pytest -v lesson_08/test_proects.py
