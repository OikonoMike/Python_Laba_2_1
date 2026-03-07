import json
import random
from typing import List, Iterable
from src.models import Task


class FileTaskSource:
    """Источник задач из файла"""

    def __init__(self, filepath: str) -> None:
        """Создаём новый источник с указанным файлом"""
        self.filepath = filepath

    def get_tasks(self) -> List[Task]:
        """Считает задачи из файла"""
        tasks = []
        with open(self.filepath, 'r', encoding='utf-8') as f: # Открываем файл на чтение
            for line in f:
                line = line.strip()
                if not line:
                    continue # Пропускаем пустые строки
                data = json.loads(line) # Преобразуем строку в словарь
                tasks.append(
                    Task(
                        id=int(data['id']),
                        payload=data.get('payload', {})
                    )
                )
        return tasks


class GeneratorTaskSource:
    """Источник задач из генератора"""

    def __init__(self, count: int = 5) -> None:
        """Создаём новый источник с указанным количеством задач"""
        if count < 0:
            raise ValueError('Количество задач не может быть отрицательным')
        self.count = count # Количество задач для генерации

    def get_tasks(self) -> Iterable[Task]:
        """Генерируем задачи"""
        for i in range(self.count): # Генерируем count задач
            yield Task(
                id=random.randint(1000, 9999),
                payload={'generated_id': i, 'value': random.randint(1, 100)}
            ) # сгенерируем случайную задачу


class ApiStubTaskSource:
    """Источник задач из API-заглушки"""

    def __init__(self, endpoint: str = 'https://api.example.com/tasks') -> None:
        """Создаём новый источник с указанным endpoint"""
        self.endpoint = endpoint

    def get_tasks(self) -> List[Task]:
        """Получаем задачи из API-заглушки"""
        return [
            Task(id=101, payload={'order_id': 5001, 'amount': 1500}),
            Task(id=102, payload={'order_id': 5002, 'amount': 2300}),
            Task(id=103, payload={'order_id': 5003, 'amount': 890}),
        ] # Имитация ответа от сервера (возвращаем список задач Task)