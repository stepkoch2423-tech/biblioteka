# Task Tracker QA Demo

Небольшой REST API-проект для сдачи QA-задания: есть задачи, тесты, покрытие кода, Locust-сценарий нагрузки и шаблон баг-репорта.

## Стек

- Python 3.12
- FastAPI
- pytest
- pytest-cov
- Locust

## Установка

```powershell
py -m pip install -r requirements.txt
py -m pip install -e .
```

## Запуск API

```powershell
py -m uvicorn task_tracker.api:app --app-dir src --reload
```

После запуска:

- Swagger UI: http://127.0.0.1:8000/docs
- Healthcheck: http://127.0.0.1:8000/health

## Основные эндпоинты

| Метод | URL | Назначение |
| --- | --- | --- |
| `GET` | `/health` | Проверка работоспособности |
| `POST` | `/tasks` | Создать задачу |
| `GET` | `/tasks` | Получить список задач |
| `GET` | `/tasks/{task_id}` | Получить задачу по ID |
| `PATCH` | `/tasks/{task_id}/status` | Изменить статус |
| `DELETE` | `/tasks/{task_id}` | Удалить задачу |

Допустимые статусы: `todo`, `in_progress`, `testing`, `done`.

## Запуск тестов

```powershell
py -m pytest
```

## Отчёт о покрытии

Команда:

```powershell
py -m pytest --cov=task_tracker --cov-report=term-missing
```

Фактический вывод от 04.06.2026:

```text
collected 18 items

tests\test_api.py ...........                                            [ 61%]
tests\test_store.py .......                                              [100%]

---------- coverage: platform win32, python 3.12.10-final-0 ----------
Name                           Stmts   Miss  Cover   Missing
------------------------------------------------------------
src\task_tracker\__init__.py       2      0   100%
src\task_tracker\api.py           42      0   100%
src\task_tracker\models.py        18      0   100%
src\task_tracker\store.py         33      0   100%
------------------------------------------------------------
TOTAL                             95      0   100%

============================= 18 passed in 1.96s ==============================
```

## Нагрузочное тестирование

1. Запустить API:

```powershell
py -m uvicorn task_tracker.api:app --app-dir src --host 127.0.0.1 --port 8000
```

2. В другом терминале запустить Locust:

```powershell
py -m locust -f locustfile.py --host http://127.0.0.1:8000
```

3. Открыть http://localhost:8089, указать число пользователей и скорость старта.

Для быстрого headless-прогона:

```powershell
py -m locust -f locustfile.py --host http://127.0.0.1:8000 --headless -u 10 -r 2 -t 30s
```

Фактический локальный headless-прогон от 04.06.2026:

```text
Aggregated: 383 requests, 0 failures, Avg 4 ms, Min 1 ms, Max 38 ms, Median 4 ms
RPS: 14.01
95-й перцентиль: 9 ms
Ошибки: 0.00%
```

В отчёт преподавателю добавьте скриншот Locust или Yandex Load Testing, где видны:

- RPS;
- 95-й перцентиль времени ответа;
- количество ошибок.

## Шаблон баг-репорта

**Название:** Нельзя изменить статус задачи на `blocked`.

**Окружение:** Windows 10/11, Python 3.12, FastAPI 0.115.6, pytest 8.3.4.

**Шаги для воспроизведения:**

1. Запустить API командой `py -m uvicorn task_tracker.api:app --app-dir src`.
2. Создать задачу через `POST /tasks` с телом `{"title": "Bug example"}`.
3. Отправить `PATCH /tasks/1/status` с телом `{"status": "blocked"}`.

**Ожидаемый результат:** API возвращает понятную ошибку валидации, задача не меняется.

**Фактический результат:** API возвращает `400 Bad Request` и сообщение `invalid status: blocked`.

**Серьёзность:** Minor.

## Доска задач

Для сдачи создайте доску в Kaiten, Weeek, Trello или Jira со стадиями:

- To Do
- In Progress
- Testing
- Done

Рекомендуемые карточки:

- Story: Реализовать REST API для управления задачами.
- Task: Настроить pytest и pytest-cov.
- Task: Добавить Locust-сценарий производительности.
- Bug: Нельзя установить недопустимый статус задачи.

Bug-карточку проведите по циклу `To Do -> In Progress -> Testing -> Done`, заполните шаблон баг-репорта и приложите скриншот результата теста или ответа API.

## Чек-лист сдачи

- [ ] Ссылка на доску Kaiten/аналог.
- [ ] Ссылка на Git-репозиторий.
- [ ] Скриншот Bug-карточки, прошедшей полный цикл.
- [ ] Скриншот или текст coverage-отчёта `pytest --cov`.
- [ ] Скриншот Locust/Yandex Load Testing с RPS и 95-м перцентилем.
- [ ] README.md в репозитории.
