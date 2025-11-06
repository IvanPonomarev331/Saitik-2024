import psycopg2
import config

hostStr = config.DB_HOST
dbPort = config.DB_PORT
dbStr = config.DB_NAME
uNameStr = config.DB_USER
dbPassStr = config.DB_PASS

try:
    connection = psycopg2.connect(host=hostStr, port=dbPort, dbname=dbStr, user=uNameStr, password=dbPassStr)

    cur = connection.cursor()

except (Exception, psycopg2.Error) as error:
    print("Error while interacting with PostgreSQL...\n", error)
    records = 0


def get_string_value(current_string):
    return "'" + current_string + "'"


def check_authorization(username, password):
    global cur

    query = "SELECT * FROM Users WHERE username=" + get_string_value(username)

    cur.execute(query)

    was_authorization = False

    for row in cur.fetchall():
        if row[3] == password:
            was_authorization = True

    return was_authorization

