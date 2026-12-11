from db_methods import (
    add_subject,
    get_subject_title,
    remove_subject,
    rename_subject,
    unique_title,
)


def test_add_subject():
    title = unique_title()
    subject_id = None
    try:
        # создаём запись
        subject_id = add_subject(title)

        # проверяем, что она появилась
        assert get_subject_title(subject_id) == title
    finally:
        # удаляем созданные данные
        if subject_id is not None:
            remove_subject(subject_id)

    assert get_subject_title(subject_id) is None


def test_update_subject():
    title = unique_title()
    new_title = unique_title("Updated")
    subject_id = None
    try:
        # создаём запись, которую будем редактировать
        subject_id = add_subject(title)
        assert get_subject_title(subject_id) == title

        # редактируем
        rename_subject(subject_id, new_title)

        # проверяем изменение
        assert get_subject_title(subject_id) == new_title
    finally:
        # удаляем созданные данные
        if subject_id is not None:
            remove_subject(subject_id)

    assert get_subject_title(subject_id) is None


def test_delete_subject():
    title = unique_title()
    subject_id = None
    try:
        # создаём запись, которую будем удалять
        subject_id = add_subject(title)
        assert get_subject_title(subject_id) == title

        # удаляем и проверяем, что записи больше нет
        remove_subject(subject_id)
        assert get_subject_title(subject_id) is None
    finally:
        # страховка: если тест упал до удаления, запись всё равно уберётся
        if subject_id is not None:
            remove_subject(subject_id)
