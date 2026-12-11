import os
import uuid

from sqlalchemy import create_engine, text

DB_URL = os.getenv(
    "DB_URL",
    "postgresql://postgres:your_password@localhost:5432/postgres",
)

engine = create_engine(DB_URL)


def unique_title(prefix="Test"):
    """Уникальное название, чтобы повторные запуски не конфликтовали."""
    return f"{prefix}_{uuid.uuid4().hex[:8]}"


def add_subject(title):
    """Добавляет предмет и возвращает его subject_id."""
    with engine.begin() as conn:
        return conn.execute(
            text(
                "INSERT INTO subject (subject_id, subject_title) "
                "SELECT COALESCE(MAX(subject_id), 0) + 1, :title "
                "FROM subject RETURNING subject_id"
            ),
            {"title": title},
        ).scalar_one()


def get_subject_title(subject_id):
    """Возвращает название предмета или None, если записи нет."""
    with engine.connect() as conn:
        return conn.execute(
            text("SELECT subject_title FROM subject WHERE subject_id = :id"),
            {"id": subject_id},
        ).scalar_one_or_none()


def rename_subject(subject_id, new_title):
    with engine.begin() as conn:
        conn.execute(
            text(
                "UPDATE subject SET subject_title = :title "
                "WHERE subject_id = :id"
            ),
            {"title": new_title, "id": subject_id},
        )


def remove_subject(subject_id):
    with engine.begin() as conn:
        conn.execute(
            text("DELETE FROM subject WHERE subject_id = :id"),
            {"id": subject_id},
        )
