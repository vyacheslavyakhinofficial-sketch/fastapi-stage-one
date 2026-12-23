from unittest.mock import Mock
import pytest
from sqlalchemy.orm import Session

from app.repositories.repositories_file import TaskRepository
from app.services.service_file import TaskService

from app.repositories.repositories_file import CategoryRepository
from app.services.service_file import CategoryService

# Фикстуры для Task
@pytest.fixture
def task_db_mock() -> Mock:
    """Создаём мок сессии БД для Task."""
    return Mock(spec=Session)

@pytest.fixture
def task_repository_mock() -> Mock:
    """Создаём мок для TaskRepository."""
    return Mock(spec=TaskRepository)

@pytest.fixture
def task_service_fixture(task_db_mock: Mock, task_repository_mock: Mock) -> TaskService:
    """Создаём мок TaskService."""
    task_service = TaskService(task_db_mock)
    task_service.repository = task_repository_mock
    return task_service

# Фикстуры для Category
@pytest.fixture
def category_db_mock() -> Mock:
    """Создаём мок сессии БД для Category."""
    return Mock(spec=Session)

@pytest.fixture
def category_repository_mock() -> Mock:
    """Создаём мок для CategoryRepository."""
    return Mock(spec=CategoryRepository)

@pytest.fixture
def category_service_fixture(category_db_mock: Mock, category_repository_mock: Mock) -> CategoryService:
    """Создаём мок categoryService."""
    category_service = CategoryService(category_db_mock)
    category_service.repository = category_repository_mock
    return category_service
