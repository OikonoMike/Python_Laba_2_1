import os
from src.models import Task
from src.sources import FileTaskSource, GeneratorTaskSource, ApiStubTaskSource
from src.collector import TaskCollector
from src.logger import log_info, log_error


def create_test_file(filepath: str) -> None:
    """Создаём тестовый файл с задачами для FileTaskSource"""
    test_data = [
        '{"id": 1, "payload": {"name": "Задача 1"}}',
        '{"id": 2, "payload": {"name": "Задача 2"}}',
        '{"id": 3, "payload": {"name": "Задача 3"}}',
    ]
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write('\n'.join(test_data))


def main() -> None:
    """Запуск обработки задач из всех источников"""

    log_info('Запуск программы')

    # создаём сборщик
    collector = TaskCollector()

    # добавляем источники (проверка контракта внутри add_source)
    collector.add_source(GeneratorTaskSource(count=3))
    collector.add_source(ApiStubTaskSource())

    # создаём тестовый файл для FileTaskSource
    test_file = 'test_tasks.json'
    create_test_file(test_file)
    collector.add_source(FileTaskSource(test_file))

    # попытка добавить невалидный источник (для демонстрации защиты)
    collector.add_source('Это строка, а не источник')
    collector.add_source(12345)

    # собираем и выводим задачи
    log_info(f'Зарегистрировано источников: {collector.get_sources_count()}')
    tasks = collector.collect_all()

    log_info(f'Всего собрано задач: {len(tasks)}')
    for task in tasks:
        log_info(f'Задача ID={task.id}, payload={task.payload}')

    # очистка тестового файла
    if os.path.exists(test_file):
        os.remove(test_file)

    log_info('Завершение работы программы')


if __name__ == '__main__':
    main()