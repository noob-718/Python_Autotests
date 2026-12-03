import uuid


# ---------- POST /projects ----------

def test_create_project_positive(api, unique_title):
    response = api.create({"title": unique_title})
    project_id = None
    try:
        assert response.status_code == 201
        project_id = response.json()["id"]
        assert project_id
    finally:
        if project_id:
            api.update(project_id, {"deleted": True})


def test_create_project_without_title_negative(api):
    response = api.create({})
    assert response.status_code == 400


# ---------- PUT /projects/{id} ----------

def test_update_project_positive(api, project):
    new_title = project["title"] + "-updated"
    response = api.update(project["id"], {"title": new_title})
    assert response.status_code == 200
    assert response.json()["id"] == project["id"]

    check = api.get(project["id"])
    assert check.json()["title"] == new_title


def test_update_nonexistent_project_negative(api):
    response = api.update(str(uuid.uuid4()), {"title": "new title"})
    assert response.status_code == 404


# ---------- GET /projects/{id} ----------

def test_get_project_positive(api, project):
    response = api.get(project["id"])
    assert response.status_code == 200
    body = response.json()
    assert body["id"] == project["id"]
    assert body["title"] == project["title"]


def test_get_nonexistent_project_negative(api):
    response = api.get(str(uuid.uuid4()))
    assert response.status_code == 404
