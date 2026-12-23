from unittest.mock import Mock

import pytest
from app.models.models_file import TaskORM
from app.schemas.schemas_file import TaskRead, TaskCreate, TaskUpdate
from app.services.service_file import TaskNotFoundError, TaskService

def test_list_task_returns_pydantic_models(
        task_service_fixture: TaskService,
        task_repository_mock: Mock,
) -> None:
    # Имитируемб что метод get_all репозитория вернёт задачи
    task_repository_mock.get_all.return_value = [
        TaskORM(id="task-1", title="Изучить pytest", completed=False),
        TaskORM(id="task-2", title="Написать первый тест", completed=True),
    ]

    result = task_service_fixture.list_tasks()

    assert result == [
        TaskRead(id="task-1", title="Изучить pytest", completed=False),
        TaskRead(id="task-2", title="Написать первый тест", completed=True),
    ]
