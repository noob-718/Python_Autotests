import os
import uuid

import pytest

from projects_api import ProjectsApi

BASE_URL = os.getenv("YOUGILE_BASE_URL", "https://ru.yougile.com/api-v2")


@pytest.fixture(scope="session")
def api():
    token = os.getenv("YOUGILE_TOKEN")
    if not token:
        pytest.fail("Не задана переменная окружения YOUGILE_TOKEN")
    return ProjectsApi(BASE_URL, token)


@pytest.fixture
def unique_title():
    return f"autotest-{uuid.uuid4().hex[:10]}"


@pytest.fixture
def project(api, unique_title):
    """Создаёт проект для теста и помечает его удалённым после теста."""
    response = api.create({"title": unique_title})
    assert response.status_code == 201, response.text
    project_id = response.json()["id"]
    yield {"id": project_id, "title": unique_title}
    api.update(project_id, {"deleted": True})
