import psycopg2
from config import DB_PASSWORD

# establishing a db connection
conn = psycopg2.connect(host='localhost', port=5432, user='postgres',
                        password=DB_PASSWORD, dbname='mama_biashara')

# creating a cur object to perform db operations
cur = conn.cursor()
