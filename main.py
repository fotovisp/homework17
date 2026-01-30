import psycopg

host = 'localhost'
port = 5432
user = 'postgres'
password = 'postgres'


def create_db(new_db):
    try:
        with psycopg.connect(host=host, port=port, user=user, password=password, dbname="postgres") as conn:
            conn.autocommit = True
            cursor = conn.execute(f"CREATE DATABASE {new_db} WITH ENCODING 'UTF8';")
            cursor.close()
    except Exception as e:
        print(e)


create_db('library')


def sql_executor(database_name, request):
    try:
        with psycopg.connect(host=host, port=port, user=user, password=password, dbname=database_name) as conn:
            with conn.execute(request):
                print("executed successfully")
    except Exception as e:
        print(e)


book_request = '''
    CREATE TABLE IF NOT EXISTS book (
    id SERIAL PRIMARY KEY,
    title        VARCHAR(50) NOT NULL,
    author       VARCHAR(50) NOT NULL,
    release_date DATE NOT NULL,
    description  VARCHAR(250) NOT NULL
);'''

book_copy_request = '''
    CREATE TABLE IF NOT EXISTS book_copy (
    id           SERIAL PRIMARY KEY,
    book_id      INTEGER NOT NULL,
    state        VARCHAR(250) NOT NULL,
    CONSTRAINT fk_book_book_copy
      FOREIGN KEY (book_id)
      REFERENCES book (id)
      ON DELETE CASCADE
    );'''

sql_executor('library', book_request)
sql_executor('library', book_copy_request)
