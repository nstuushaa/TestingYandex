# Тестовый фреймворк для API Petstore

Этот проект представляет собой тестовый фреймворк для проверки API Petstore (Swagger).  
Он включает набор автоматизированных тестов, вспомогательные утилиты и конфигурацию для pytest.

## 📌 Требования

- Python 3.9+
- Библиотеки: `pytest`, `requests`
- Доступ к API Petstore (https://petstore.swagger.io)

## 🛠 Установка

1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/your-repo/TestingYandex.git
   cd TestingYandex

2. Установите зависимости:

       pip install -r requirements.txt
   
3. Структура проекта

        ├── .venv/                  # Встроенный модуль, для создания виртуального окружения
        ├── tests/                  # Тесты
        │   ├── assets              # Папка с материалами для проверок (изображение, прочие)
        │   ├── pet                 # Папка с тестами для pet
        │   ├── store               # Папка с тестами для store
        │   └── user                # Папка с тестами для user
        ├── utils/
        │   ├── api_client.py       # Клиент для работы с API
        │   └── conftest.py         # Фикстуры pytest
        └── README.md

## 🚀 Запуск тестов

По отдельности, можно запустить тест командой:
                  
      pytest tests/pet/{название файла с тестами}/{наименование теста}.py -v

Все тесты, можно запустить тест командой:

      pytest tests/ -v  # Все тесты

Также, можно воспользоваться интерактивной кнопкой в PyCharm ▶️ (зеленая кнопка запуска), рядом с интерисующим вас тестом.

## 📝 Пример теста

      def test_create_user():
          user_data = {
              "id": 1,
              "username": "testuser",
              "email": "test@example.com"
          }
          response = post("/user", json=user_data)
          assert response.status_code == 200




    

  
