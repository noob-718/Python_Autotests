import os
import random
import uuid

import pytest
from sqlalchemy import create_engine, text

DB_URL = os.getenv(
    "DB_URL",
    "postgresql://postgres:your_password@localhost:5432/postgres",
)


@pytest.fixture(scope="module")
def engine():
    engine = create_engine(DB_URL)
    yield engine
    engine.dispose()


def create_subject(engine):
    """Добавляет предмет с уникальным названием и возвращает его данные."""
    subject_id = random.randint(100000, 999999)
    title = f"Test_{uuid.uuid4().hex[:8]}"
    with engine.begin() as conn:
        conn.execute(
            text(
                "INSERT INTO subject (subject_id, subject_title) "
                "VALUES (:id, :title)"
            ),
            {"id": subject_id, "title": title},
        )
    return {"id": subject_id, "title": title}


def delete_subject(engine, title):
    with engine.begin() as conn:
        conn.execute(
            text("DELETE FROM subject WHERE subject_title = :title"),
            {"title": title},
        )


@pytest.fixture
def subject(engine):
    """Создаёт предмет для теста и удаляет его после теста."""
    data = create_subject(engine)
    yield data
    delete_subject(engine, data["title"])


def test_add_subject(engine):
    data = create_subject(engine)
    try:
        with engine.connect() as conn:
            row = conn.execute(
                text(
                    "SELECT subject_id, subject_title FROM subject "
                    "WHERE subject_title = :title"
                ),
                {"title": data["title"]},
            ).one()
        assert row.subject_id == data["id"]
        assert row.subject_title == data["title"]
    finally:
        delete_subject(engine, data["title"])


def test_update_subject(engine, subject):
    new_title = f"Updated_{uuid.uuid4().hex[:8]}"
    subject["title"] = new_title  # чтобы фикстура удалила по новому имени

    with engine.begin() as conn:
        conn.execute(
            text(
                "UPDATE subject SET subject_title = :title "
                "WHERE subject_id = :id"
            ),
            {"title": new_title, "id": subject["id"]},
        )

    with engine.connect() as conn:
        title = conn.execute(
            text("SELECT subject_title FROM subject WHERE subject_id = :id"),
            {"id": subject["id"]},
        ).scalar_one()
    assert title == new_title


def test_delete_subject(engine, subject):
    with engine.begin() as conn:
        conn.execute(
            text("DELETE FROM subject WHERE subject_id = :id"),
            {"id": subject["id"]},
        )

    with engine.connect() as conn:
        row = conn.execute(
            text("SELECT 1 FROM subject WHERE subject_id = :id"),
            {"id": subject["id"]},
        ).first()
    assert row is None
