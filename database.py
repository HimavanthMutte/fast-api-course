from sqlmodel import SQLModel, create_engine

import models

sql_file_name = "database.db"

sql_url = f"sqlite:///{sql_file_name}"

engine = create_engine(sql_url, echo=True)


def create_db_and_table():
    SQLModel.metadata.create_all(engine)
