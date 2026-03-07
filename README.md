# Лабораторная работа №1: Источники задач и контракты

---

## Структура репозитория
```
Python_Laba_2_1/
├── src/
│   ├── __init__.py
│   ├── models.py          # Task + Protocol
│   ├── sources.py         # источники задач
│   ├── collector.py       # сборщик с проверкой контракта
│   ├── main.py            # основной файл запуска
│   └── logger.py          # логирование в shell.log
├── tests/
│   ├── __init__.py
│   └── test_for_all.py    # Тесты
├── .gitignore
├── .pre-commit-config.yaml
├── pyproject.toml
├── README.md
└── requirements.txt
```
---

## Цель работы

Освоить **duck typing** и **контрактное программирование** на примере источников задач.

### Ключевые концепции
- **Protocol** — описание контракта для статической проверки типов
- **@runtime_checkable** — возможность проверки контракта через `isinstance()` в runtime
- **Generic[T]** — гибкий тип для `payload` задачи
- **Duck Typing** — источники не наследуются, но имеют одинаковый интерфейс

### Описание концептов

 - `src/models.py` - Модель `Task` и контракт `TaskSource` (Protocol)
 - `src/sources.py` - Три источника задач: из файла, генератор, API-заглушка 
 - `src/collector.py` - Сборщик задач — проверяет контракт через `isinstance()` 
 - `src/logger.py` - Логирование — записывает события в `src/shell.log` 
 - `src/main.py` - Точка входа — демонстрирует работу всех компонентов 
 - `tests/test_for_all.py` - Тесты для всех компонентов


---
## Для запуска программы

### 1) Клонирование репозитория
```bash
git clone https://github.com/OikonoMike/Python_Laba_2_1.git
```

### 2) Установка зависимостей
```bash
pip install -r requirements.txt
```

### 3) Запуск программы
```bash
python -m src.main
```

### 4) Запуск тестов
```bash
pytest -v
```
