import faker
import random
from student_table import StudentTable
import os
from dotenv import load_dotenv

load_dotenv()

DB = os.getenv("DB")

fake = faker.Faker()
user_id = fake.random_int(min=500, max=20000, step=50)

LEVEL = [
    "Beginner",
    "Elementary",
    "Pre-Intermediate",
    "Upper-Intermediate",
]
EDUCATION_FORM = ["personal", "group"]
SUBJECT_ID = list(range(1, 16))

db = StudentTable(DB)


def test_add_student():
    level = random.choice(LEVEL)
    education_form = random.choice(EDUCATION_FORM)
    subject_id = random.choice(SUBJECT_ID)

    # вставляю строку в таблицу
    db.insert(user_id, level, education_form, subject_id)
    # получаю список словарей
    rows = db.get_by_id(user_id)
    # удаляю строку
    db.delete(user_id)
    # первый элемент списка
    row = rows[0]
    assert row["level"] == level
    assert row["education_form"] == education_form
    assert row["subject_id"] == subject_id


def test_update():
    level = random.choice(LEVEL)
    education_form = random.choice(EDUCATION_FORM)
    subject_id = random.choice(SUBJECT_ID)

    # вставляю строку в таблицу
    db.insert(user_id, level, education_form, subject_id)
    # получаю список словарей
    rows = db.get_by_id(user_id)

    # задаю другую форму образования
    new_education_form = random.choice(EDUCATION_FORM)
    # изменяю форму образования
    db.update(new_education_form, rows[0]["user_id"])
    # список словарей с измененной формой образования
    row_after = db.get_by_id(user_id)
    # удаляю строку
    db.delete(user_id)

    assert row_after[0]["user_id"] == rows[0]["user_id"]
    assert row_after[0]["education_form"] == new_education_form


def test_delete():
    level = random.choice(LEVEL)
    education_form = random.choice(EDUCATION_FORM)
    subject_id = random.choice(SUBJECT_ID)

    db.insert(user_id, level, education_form, subject_id)

    db.delete(user_id)
    row_after = db.get_by_id(user_id)

    assert len(row_after) == 0
