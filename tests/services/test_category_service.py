from unittest.mock import Mock

import pytest
from app.models.models_file import CategoryORM
from app.schemas.schemas_file import CategoryRead, CategoryCreate, CategoryUpdate
from app.services.service_file import CategoryNotFoundError, CategoryService

def test_list_category_returns_pydantic_models(
        category_service_fixture: CategoryService,
        category_repository_mock: Mock,
) -> None:
    # Имитируемб что метод get_all репозитория вернёт задачи
    category_repository_mock.get_all.return_value = [
        CategoryORM(id="task-1", name="Изучить pytest", completed=False),
        CategoryORM(id="task-2", name="Написать первый тест", completed=True),
    ]

    result = category_service_fixture.list_categories()

    assert result == [
        CategoryRead(id="task-1", name="Изучить pytest", completed=False),
        CategoryRead(id="task-2", name="Написать первый тест", completed=True),
    ]
