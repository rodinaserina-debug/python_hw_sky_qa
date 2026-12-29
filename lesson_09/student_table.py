import random
from sqlalchemy import create_engine, text


class StudentTable:

    __scripts = {
        "insert_new": text(
            "insert into student(user_id, level, education_form, subject_id) "
            "values (:new_id, :new_level, :new_education_form, "
            ":new_subject_id)"),
        "update_to_education_form": text(
            "update student set education_form = :ed_form "
            "where user_id = :u_id"),
        "delete_by_id": text("delete from student where user_id = :id_delete"),
        "select_by_id": text(
            "select user_id, level, education_form, subject_id "
            "from student where user_id = :select_id")
    }

    def __init__(self, connection_string):
        self.__db = create_engine(connection_string)

    def insert(self, user_id, level, education_form, subject_id):
        conn = self.__db.connect()
        transaction = conn.begin()

        rows = conn.execute(self.__scripts["insert_new"], {
            "new_id": user_id,
            "new_level": level,
            "new_education_form": education_form,
            "new_subject_id": subject_id
        })
        transaction.commit()
        conn.close()
        return rows

    def update(self, education_form, user_id):
        conn = self.__db.connect()
        transaction = conn.begin()

        conn.execute(self.__scripts["update_to_education_form"], {
            "ed_form": education_form,
            "u_id": user_id
        })
        transaction.commit()
        conn.close()

    def delete(self, user_id):
        conn = self.__db.connect()
        transaction = conn.begin()

        conn.execute(
            self.__scripts["delete_by_id"], {"id_delete": user_id})

        transaction.commit()
        conn.close()

    def get_by_id(self, user_id):
        conn = self.__db.connect()

        result = conn.execute(
            self.__scripts["select_by_id"], {"select_id": user_id})
        rows = result.mappings().all()

        conn.close()
        return rows
