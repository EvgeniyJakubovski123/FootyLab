from sqlalchemy import text

from footylab.database.session import engine


with engine.connect() as connection:
    result = connection.execute(text("SELECT current_database(), current_user"))

    print(result.one())
