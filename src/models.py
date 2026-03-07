from dataclasses import dataclass
from typing import Protocol, Iterable, TypeVar, Generic, runtime_checkable

# Переменная типа для Generic — payload может быть любым типом
T = TypeVar('T')

@dataclass
class Task(Generic[T]):
    """Задача — единица работы в платформе"""
    id: int # Уникальный идентификатор задачи
    payload: T # Данные задачи (произвольный тип T)


@runtime_checkable
class TaskSource(Protocol):
    """Контракт для всех источников задач"""

    def get_tasks(self) -> Iterable[Task]:
        """Получить итерируемый объект с задачами"""
        ... # Returns: Iterable[Task]: Последовательность задач