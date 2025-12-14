Автотест страницы авторизации

Проект содержит набор автоматизированных тестов для страницы авторизации сайта https://www.saucedemo.com. 
Тесты написаны на Python с использованием библиотек Playwright и, Pytest и Allure. 

Структура проекта

    pages/ — Page Object (base_page.py, authorization_page.py)
    tests/ — тесты (tests/test_authorization_page.py)
    conftest.py — фикстуры pytest (создаёт Playwright page)
    requirements.txt — Python-зависимости
    Dockerfile — образ для запуска тестов в контейнере
    docker-compose.yml — docker-compose для удобного запуска
    pytest.ini — маркеры pytest

Описание

    Фикстура browser (conftest.py) запускает Playwright (chromium), создаёт context и page и передаёт page в тесты.
    Тест использует AuthorizationPage (наследует BasePage), выполняет шаги:
        open_auth_page(): открывает базовый URL и проверяет видимость формы.
        enter_username()/enter_password(): заполняют поля и проверяют, что значение установлено.
        click_login_button(): кликает кнопку Login.
        check_error_message(): проверяет сообщение об ошибке (в коде — assert, что элемент не видим).
        check_url_changed(): проверяет, что URL изменился при успешном входе.
        check_item_list_available(): проверяет видимость блока с товарами, после успешной авторизации.
    Все методы обёрнуты в allure.step для формирования отчёта Allure.
    tests/test_authorization_page.py параметризует наборы данных (успешный и несколько негативных кейсов). 

    В tests/test_authorization_page.py часть параметров помечена pytest.mark.xfail — это означает, что эти сценарии 
    ожидаемо завершатся неудачей. Причины: 
        - Негативные кейсы (пустые username/password, заблокированный пользователь) преднамеренно проверяют неверные 
        вводы и ожидают ошибочную логику авторизации. Тесты помечены как xfail для того, чтобы при проверке результат 
        не засчитал прогон как «упавший».

Как развернуть проект локально  

    Клонируйте репозиторий:
    git clone https://github.com/Hlamingo/test_authorization.git
    
    Перейдите в папку с проектом:
    cd <папка_репозитория>

    Создайте и активируйте виртуальное окружение:
    python3.10 -m venv venv
    source venv/bin/activate   (Linux/macOS)
    venv\Scripts\activate      (Windows)

    Установите зависимости:
    pip install -r requirements.txt

    Установите браузер Playwright:
    playwright install chromium

Запуск тестов локально

    Запуск всех тестов:
    pytest tests/test_authorization_page.py
    
    В тесте test_authorization_page.py тест-кейсы разделены (промаркированы) на позитивные и негативные тест-кейсы

    Запуск тестов с определенным маркером:
    pytest -m positive tests/test_authorization_page.py (запускает позитивные кейсы)
    pytest -m negative tests/test_authorization_page.py (запускает негативные кейсы)

Allure-отчёты (локально)

    Для корректной работы Allure предварительно нужно установить allure со всеми зависимостями
    (см. официальную документацию Allure 2 https://allurereport.org/docs/v2/install/)

    Запуск тестов с генерацией allure-отчета:
    pytest --allure-dir=allure-results tests/test_authorization_page.py

    Есть 2 способа сгенерировать и открыть отчёт:
    
    allure serve allure-results
    После запуска команды отчет будет сгенерирован, в консоли отобразится ссылка на  отчет.
    
    allure generate allure-results -o allure-report && allure open allure-report 
    После запуска команды, отчет будет сгенерирован в отдельную директорию. Для просмотра отчета, требуется записутить 
    файл allure-report/index.html с помощью браузера.

Запуск в Docker (рекомендуется для воспроизводимости)

    Убедитесь, что Docker установлен и запущен.
    В корне проекта есть Dockerfile и docker-compose.yml.
    
    Построить образ и запустить контейнер через docker-compose: 
    docker-compose up --build 
    По умолчанию команда в контейнере запускает pytest и пишет результаты в папку allure-results (см. volume в 
    docker-compose).

