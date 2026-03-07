from typing import List, Any
from src.models import Task, TaskSource
from src.logger import log_info, log_error


class TaskCollector:
    """Сборщик задач из различных источников"""

    def __init__(self) -> None:
        """Инициализируем пустую коллекцию источников"""
        self._sources: List[TaskSource] = []

    def add_source(self, source: Any) -> bool:
        """Добавляем источник в коллекцию"""
        # runtime-проверка контракта
        if not isinstance(source, TaskSource):
            log_error(f'Контракт нарушен: {type(source).__name__} не является TaskSource')
            return False # источник не прошёл проверку

        self._sources.append(source) #
        log_info(f'Источник добавлен: {type(source).__name__}')
        return True # источник добавлен

    def collect_all(self) -> List[Task]:
        """Собираем задачи из всех источников"""
        tasks: List[Task] = []
        for source in self._sources:
            log_info(f'Обработка источника: {type(source).__name__}')
            try:
                tasks.extend(source.get_tasks())
            except Exception as e:
                log_error(f'Ошибка при получении задач: {e}')
                continue # Продолжаем со следующим источником
        return tasks # Список всех задач из всех источников

    def get_sources_count(self) -> int:
        """Получаем количество зарегистрированных источников"""
        return len(self._sources) # количество источников