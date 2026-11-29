import psycopg2
from config import DB_PASSWORD

# establishing a db connection
conn = psycopg2.connect(host='localhost', port=5432, user='postgres',
                        password=DB_PASSWORD, dbname='mama_biashara')

# creating a cur object to perform db operations
cur = conn.cursor()

def insert_user(user_details):
    cur.execute("insert into users(full_name, phone_number, email, password) values(%s, %s, %s, %s)", user_details)
    conn.commit()


def get_user_by_email(email):
    cur.execute("select * from users where email = %s", (email,))
    user = cur.fetchone()
    return user