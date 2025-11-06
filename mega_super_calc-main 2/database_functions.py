
import psycopg2
import json
import time
import generators
import config

# connection information

hostStr = config.DB_HOST
dbPort = config.DB_PORT
dbStr = config.DB_NAME
uNameStr = config.DB_USER
dbPassStr = config.DB_PASS

print(dbPort)

try:
    connection = psycopg2.connect(host=hostStr, port=dbPort, dbname=dbStr, user=uNameStr, password=dbPassStr)

    cur = connection.cursor()

except (Exception, psycopg2.Error) as error:
    print("Error while interacting with PostgreSQL...\n", error)
    exit(1)


def create_tables():
    global cur, connection

    query = "CREATE TABLE IF NOT EXISTS Users" \
            "(" \
            "user_id SERIAL PRIMARY KEY," \
            "username VARCHAR(30)," \
            "email VARCHAR(30)," \
            "password VARCHAR(50)" \
            ");"

    cur.execute(query)

    query = "CREATE TABLE IF NOT EXISTS Rating" \
            "(" \
            "user_id SERIAL PRIMARY KEY," \
            "rating INT" \
            ");"

    cur.execute(query)

    query = "CREATE TABLE IF NOT EXISTS Problems (" \
            "problem_id SERIAL primary key," \
            "user_id INT," \
            "foreign KEY(user_id) references Users(user_id)," \
            "task_status INT," \
            "task VARCHAR(100)," \
            "answer FLOAT" \
            ");"

    cur.execute(query)

    connection.commit()


def get_string_value(current_string):
    return "'" + current_string + "'"


def get_int_value(current_number):
    return str(current_number)


def get_datetime():
    return time.mktime(time.gmtime(time.time()))


# check including username/email in data

def check_username_in_data(username):
    global cur

    query = "SELECT * FROM Users WHERE username=" + get_string_value(username)

    cur.execute(query)

    values = cur.fetchall()

    if len(values) > 0:
        return True
    else:
        return False


def check_email_in_data(email):
    global cur

    query = "SELECT * FROM Users WHERE email=" + get_string_value(email)

    cur.execute(query)

    values = cur.fetchall()

    if len(values) > 0:
        return True
    else:
        return False


# registration of new user

default_rating = 1


def add_new_user(username, email, password):
    global cur, connection

    if check_username_in_data(username) or check_email_in_data(email):
        return False

    query = "INSERT INTO Users(username, email, password) Values(" + get_string_value(username) + "," + \
            get_string_value(email) + "," + get_string_value(password) + ")"

    cur.execute(query)

    user_id = get_user_id_from_username(username)

    query = "INSERT INTO Rating(user_id, rating) Values(" + get_int_value(user_id) + ", " + \
            get_int_value(default_rating) + ")"

    cur.execute(query)

    connection.commit()

    return True


# get user_id from username/email

def get_user_id_from_username(username):
    global cur

    query = "SELECT * FROM Users WHERE username=" + get_string_value(username)

    cur.execute(query)

    values = cur.fetchall()

    if len(values) > 0:
        assert len(values) == 1
        return values[0][0]
    else:
        return None


def get_user_id_from_email(email):
    global cur

    query = "SELECT * FROM Users WHERE email=" + get_string_value(email)

    cur.execute(query)

    values = cur.fetchall()

    if len(values) > 0:
        assert len(values) == 1
        return values[0][0]
    else:
        return None


# update Users data

def update_user_username(old_username, new_username):
    global cur, connection

    if not check_username_in_data(old_username) or check_username_in_data(new_username):
        return False

    user_id = get_user_id_from_username(old_username)

    query = "UPDATE Users SET username=" + get_string_value(new_username) + " WHERE user_id=" + \
            get_int_value(user_id)

    cur.execute(query)

    connection.commit()

    return True


def update_user_email(old_email, new_email):
    global cur, connection

    if not check_email_in_data(old_email) or check_email_in_data(new_email):
        return False

    user_id = get_user_id_from_email(old_email)

    query = "UPDATE Users SET email=" + get_string_value(new_email) + " WHERE user_id=" + \
            get_int_value(user_id)

    cur.execute(query)

    connection.commit()

    return True


def update_user_password(username, new_password):
    global cur, connection

    if not check_username_in_data(username):
        return False

    user_id = get_user_id_from_username(username)

    query = "UPDATE Users SET password=" + get_string_value(new_password) + " WHERE user_id=" + \
            get_int_value(user_id)

    cur.execute(query)

    connection.commit()

    return True


# work with Rating table

def get_rating_of_user(user_id):
    global cur

    query = "SELECT * FROM Rating WHERE user_id=" + get_int_value(user_id)

    cur.execute(query)

    data = cur.fetchall()

    if len(data) == 0:
        return None

    assert len(data) == 1

    return data[0][1]


def update_rating_of_user(user_id, new_rating):
    global cur, connection

    query = "UPDATE Rating SET rating=" + get_int_value(new_rating) + " WHERE user_id=" + get_int_value(user_id)

    cur.execute(query)

    connection.commit()


# work with Problems table


def add_new_problem(user_id, type_task):
    global cur, connection

    if type_task == 1:
        task = generators.get_task1()
        while len(task[0]) > 95:
            task = generators.get_task1()
    elif type_task == 2:
        task = generators.get_task2()
        while len(task[0]) > 95:
            task = generators.get_task2()
    elif type_task == 3:
        task = generators.get_task3()
        while len(task[0]) > 95:
            task = generators.get_task3()

    print(task[0])

    query = "INSERT INTO Problems(user_id, task_status, task, answer) Values(" + \
            get_int_value(user_id) + ", " + get_int_value(-1) + ", " + \
            get_string_value(task[0]) + ", " + get_int_value(task[1]) + ")"

    cur.execute(query)

    connection.commit()

    query = "SELECT * FROM Problems WHERE user_id=" + get_int_value(user_id)

    cur.execute(query)

    problem_data = cur.fetchall()

    assert len(problem_data) > 0

    return [problem_data[-1][0], task[0]]


def check_problem_answer(problem_id, user_answer, task_status):
    global cur

    query = "SELECT * FROM Problems WHERE problem_id=" + get_int_value(problem_id)

    cur.execute(query)

    problem_data = cur.fetchall()

    assert len(problem_data) == 1

    problem_answer = problem_data[0][4]

    if problem_answer == user_answer:
        if task_status == 1:
            update_problem_status(problem_id, 1)
        else:
            update_problem_status(problem_id, 2)
        return 1
    else:
        update_problem_status(problem_id, 3)
        return 0


def update_problem_status(problem_id, new_status):
    global cur, connection

    query = "UPDATE Problems SET task_status=" + get_int_value(new_status) + " WHERE problem_id=" + get_int_value(problem_id)

    cur.execute(query)

    connection.commit()

# get history


def get_history_from_user(user_id):
    global cur

    query = "SELECT * FROM Problems WHERE user_id=" + get_int_value(user_id)

    cur.execute(query)

    problems_history = cur.fetchall()

    history = {}
    current_history_id = 0

    def cmp(data):
        return [-data[2], -data[0]]

    problems_history = list(problems_history)
    problems_history.sort(key = cmp)

    for problem_data in problems_history:
        if problem_data[2] != -1:
            history[current_history_id] = json.dumps({1: problem_data[0], 2: problem_data[3], 3: problem_data[2]})
            current_history_id += 1

    return history


create_tables()

# cur.close()
# connection.close()
