from flask import Flask, request, jsonify
import jwt
import datetime
import database_functions
import authorization
import config

app = Flask(__name__)

file = open('privatekey', 'r')
private_key = file.read()
file.close()

file = open('publickey', 'r')
public_key = file.read()
file.close()


def gen_acc_token(user_id):
    token = jwt.encode({'user_id': user_id, 'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=1)},
                       private_key, algorithm='RS256')
    return token


def gen_refresh_token(user_id):
    refresh_token = jwt.encode(
        {'user_id': user_id, 'exp': datetime.datetime.utcnow() + datetime.timedelta(days=1)}, private_key,
        algorithm='RS256')

    return refresh_token


@app.route('/home')
def home():
    return jsonify({f"Bla bla bla"})


@app.route('/api/v1/user', methods=["POST"])
def sign_up():
    body = request.get_json()
    username = body['username']
    password = body['password']
    email = body['email']
    if database_functions.add_new_user(username, email, password):
        return jsonify({'message': f'User is created'})
    else:
        return jsonify({'message': f'Such email/username is already exist'})


@app.route('/api/v1/solve', methods=["POST"])
def solve():
    refresh()
    body = request.get_json()
    task_id = body["task_id"]
    task_flag = body["task_flag"]
    answer = body["answer"]
    return jsonify({"ans": database_functions.check_problem_answer(task_id, answer, task_flag)})


def extract_user_id_from_refresh_token(token):
    try:
        decoded_token = jwt.decode(token, public_key, algorithms=['RS256'])
        user_id = decoded_token.get('user_id')
        return user_id
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None


@app.route('/api/v1/generation', methods=["POST"])
def gen():
    refresh()
    body = request.get_json()
    type = body['type']
    token = request.headers['Authorization']
    user_id = extract_user_id_from_refresh_token(token)
    problem_data = database_functions.add_new_problem(user_id, type)
    return jsonify({"task": problem_data[1], "task_id": problem_data[0]})


@app.route('/api/v1/history', methods=["GET"])
def history():
    refresh()
    token = request.headers['Authorization']
    user_id = extract_user_id_from_refresh_token(token)
    return jsonify(database_functions.get_history_from_user(user_id))


@app.route('/api/v1/login', methods=['POST'])
def login_user():
    body = request.get_json()
    username = body['username']
    password = body['password']
    if authorization.check_authorization(username, password):
        token = gen_acc_token(database_functions.get_user_id_from_username(username))
        refresh_token = gen_refresh_token(database_functions.get_user_id_from_username(username))
        return jsonify({'token': token, 'refresh_token': refresh_token})
    else:
        return jsonify({'message': f'Something was wrong'})


@app.route('/api/v1/refresh', methods=['POST'])
def refresh():
    token = request.headers['Authorization']
    print(token)
    if token:
        try:
            decoded_token = jwt.decode(token, public_key, algorithm='RS256')
            user_id = decoded_token['user_id']
            token = gen_acc_token(user_id)
            refresh_token = gen_refresh_token(user_id)
            return jsonify({'token': token.encode(), 'refresh_token': refresh_token.encode()})
        except jwt.ExpiredSignatureError:
            return jsonify({'message': 'Token has expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'message': 'Invalid token'}), 401
    return jsonify({'message': 'No token provided'}), 401


if __name__ == "__main__":
    app.run(debug=True, host=config.APP_HOST, port=config.APP_PORT)
