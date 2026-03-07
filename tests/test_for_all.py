import pytest
import os
from src.models import Task, TaskSource
from src.sources import FileTaskSource, GeneratorTaskSource, ApiStubTaskSource
from src.collector import TaskCollector


class TestTask:
    """Тесты модели Task"""

    def test_task_creation_string(self) -> None:
        """Создание задачи со строковым payload"""
        task = Task(id=1, payload='test')
        assert task.id == 1
        assert task.payload == 'test'

    def test_task_creation_int(self) -> None:
        """Создание задачи с числовым payload"""
        task = Task(id=2, payload=42)
        assert isinstance(task.payload, int)

    def test_task_creation_dict(self) -> None:
        """Создание задачи со словарём в payload"""
        task = Task(id=3, payload={'key': 'value'})
        assert isinstance(task.payload, dict)

    def test_task_generic_type(self) -> None:
        """Проверка Generic типизации"""
        task_str: Task[str] = Task(id=1, payload='text')
        task_int: Task[int] = Task(id=2, payload=100)
        assert isinstance(task_str.payload, str)
        assert isinstance(task_int.payload, int)


class TestTaskSource:
    """Тесты источников задач"""

    def test_file_source_contract(self) -> None:
        """FileSource соответствует контракту TaskSource"""
        source = FileTaskSource('test.txt')
        assert isinstance(source, TaskSource)

    def test_generator_source_contract(self) -> None:
        """GeneratorSource соответствует контракту TaskSource"""
        source = GeneratorTaskSource()
        assert isinstance(source, TaskSource)

    def test_api_source_contract(self) -> None:
        """ApiStubTaskSource соответствует контракту TaskSource"""
        source = ApiStubTaskSource()
        assert isinstance(source, TaskSource)

    def test_file_source_returns_tasks(self) -> None:
        """FileSource возвращает задачи"""
        test_file = 'test_tasks.json'
        with open(test_file, 'w') as f:
            f.write('{"id": 1, "payload": {"test": 1}}\n')

        source = FileTaskSource(test_file)
        tasks = list(source.get_tasks())

        assert len(tasks) > 0
        assert isinstance(tasks[0], Task)

        os.remove(test_file)

    def test_generator_source_yields_tasks(self) -> None:
        """GeneratorSource генерирует задачи"""
        source = GeneratorTaskSource(count=5)
        tasks = list(source.get_tasks())
        assert len(tasks) == 5

    def test_generator_source_negative_count(self) -> None:
        """GeneratorSource выбрасывает ошибку при отрицательном count"""
        with pytest.raises(ValueError):
            GeneratorTaskSource(count=-1)

    def test_api_source_returns_tasks(self) -> None:
        """ApiStubTaskSource возвращает задачи"""
        source = ApiStubTaskSource()
        tasks = source.get_tasks()
        assert len(tasks) == 3


class TestCollector:
    """Тесты сборщика задач"""

    def test_add_valid_source(self) -> None:
        """Добавление валидного источника"""
        collector = TaskCollector()
        result = collector.add_source(ApiStubTaskSource())
        assert result is True
        assert collector.get_sources_count() == 1

    def test_add_invalid_source_string(self) -> None:
        """Добавление невалидного источника (строка)"""
        collector = TaskCollector()
        result = collector.add_source('invalid')
        assert result is False
        assert collector.get_sources_count() == 0

    def test_add_invalid_source_int(self) -> None:
        """Добавление невалидного источника (число)"""
        collector = TaskCollector()
        result = collector.add_source(12345)
        assert result is False

    def test_collect_all_tasks(self) -> None:
        """Сбор задач из всех источников"""
        collector = TaskCollector()
        collector.add_source(GeneratorTaskSource(count=2))
        collector.add_source(ApiStubTaskSource())

        tasks = collector.collect_all()
        assert len(tasks) >= 2

    def test_collect_empty(self) -> None:
        """Сбор задач из пустой коллекции"""
        collector = TaskCollector()
        tasks = collector.collect_all()
        assert tasks == []


class TestContractViolation:
    """Тесты нарушения контракта"""

    def test_string_not_task_source(self) -> None:
        """Строка не соответствует контракту"""
        assert not isinstance('string', TaskSource)

    def test_int_not_task_source(self) -> None:
        """Число не соответствует контракту"""
        assert not isinstance(123, TaskSource)

    def test_list_not_task_source(self) -> None:
        """Список не соответствует контракту"""
        assert not isinstance([], TaskSource)

    def test_dict_not_task_source(self) -> None:
        """Словарь не соответствует контракту"""
        assert not isinstance({}, TaskSource)