# Sprint_7

Автотесты API учебного сервиса Яндекс Самокат.

## Установка

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

## Запуск тестов

```bash
pytest
```

В `pytest.ini` уже настроена генерация результатов Allure в папку `target/allure-results`.

## Открыть Allure-отчёт локально

```bash
allure serve target/allure-results
```

## Что коммитить для отчёта

Папка `target` находится в `.gitignore`, но результаты Allure можно добавить принудительно:

```bash
git add -f target/allure-results/.
git commit -m "add allure report"
git push
```
# Sprint_7
