import pytest
import os
from dotenv import load_dotenv
from faker import Faker
from proects_api import ProjectsApi
from config import BASE_URL, NAME_COMPANY

load_dotenv()

LOGIN = os.getenv("LOGIN")
PASSWORD = os.getenv("PASSWORD")

fake = Faker()
title_project = fake.catch_phrase()

api = ProjectsApi(BASE_URL, LOGIN, PASSWORD, NAME_COMPANY)


@pytest.fixture
def created_project():
    resp = api.create_projects(title_project)
    assert resp.status_code == 201
    project_id = resp.json()["id"]
    yield project_id
    api.delete_project(True, project_id)


# ---------- POST ----------
@pytest.mark.positive
def test_create_projects_positive():
    assert created_project is not None


@pytest.mark.negative
def test_create_projects_negative_code():
    resp = api.create_projects("")
    body = resp.json()
    assert resp.status_code == 400
    assert "message" in body


# ---------- GET ----------
@pytest.mark.positive
def test_get_project_id_positive(created_project):
    resp = api.get_project_id(created_project)
    assert resp.status_code == 200
    result = resp.json()
    assert result["id"] == created_project


@pytest.mark.negative
def test_get_project_id_negative():
    fake_id = fake.uuid4()
    resp = api.get_project_id(fake_id)
    body = resp.json()
    assert resp.status_code == 404
    assert body["message"] == "Проект не найден"
    assert body["error"] == "Not Found"


# ---------- PUT (удаление) ----------
@pytest.mark.positive
def test_delete_project_positive(created_project):
    delete = api.delete_project(True, created_project)
    delete_result = api.get_project_id(created_project)

    assert delete.status_code == 200
    assert delete.json()["id"] == created_project
    assert delete_result.json()["deleted"] is True


@pytest.mark.negative
def test_delete_project_negative():
    fake_id = "00000000-0000-0000-0000-000000000000"
    resp = api.delete_project(True, fake_id)
    body = resp.json()
    assert resp.status_code == 404
    assert body["message"] == "Проект не найден"
    assert body["error"] == "Not Found"
