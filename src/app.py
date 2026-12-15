from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import json
import os
import debugpy

# debugpy.listen(("0.0.0.0", 5678))
# print("Жду подключения отладчика...")
# debugpy.wait_for_client()

app = Flask(__name__)
app.secret_key = 'change_this_to_secure_random_value'  #  — заменить 

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, 'data', 'users.json')

def load_users():
    if not os.path.exists(DATA_FILE):
        return {}
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_users(users):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

@app.route('/')
def index():
    if 'username' in session:
        return redirect(url_for('chat'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        if not username or not password or not email:
            flash('Заполните все поля', 'error')
            return render_template('register.html')
        users = load_users()
        if username in users:
            flash('Пользователь уже существует', 'error')
            return render_template('register.html')
        # Хешируем пароль
        pw_hash = generate_password_hash(password)
        users[username] = {"email": email, "password": pw_hash}
        save_users(users)
        flash('Регистрация прошла успешно. Войдите.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        users = load_users()
        user = users.get(username)
        if user and check_password_hash(user['password'], password):
            session['username'] = username
            flash('Вы успешно вошли', 'success')
            return redirect(url_for('chat'))
        flash('Неверный логин или пароль', 'error')
        return render_template('login.html')
    if request.method == 'GET':
        textUser = request.args.get("q")
        return render_template('login.html', textUser=textUser)
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    flash('Вы вышли', 'info')
    return redirect(url_for('login'))


@app.route('/chatwithoutxxs', methods=['GET'])
def chatwithoutxxs():
    if 'username' not in session:
        return redirect(url_for('login'))
    # На начальном этапе просто отображаем шаблон с чатом (пустым)
    return render_template('chatwithoutxxs.html',
        username=session.get('username') or '',
        messages=session.get('messages') or []
    )

@app.route('/chat', methods=['GET'])
def chat():
    if 'username' not in session:
        return redirect(url_for('login'))
    # На начальном этапе просто отображаем шаблон с чатом (пустым)
    return render_template(
        'chat.html',
        username=session.get('username') or '',
        messages=session.get('messages') or []
    )

@app.route('/send', methods=['POST'])
def send():
    if 'username' not in session:
        return redirect(url_for('login'))
    message = request.form.get('message', '')
    # Для демонстрации: просто передаем сообщение в шаблон; позже здесь будут показываться XSS и защита
    # В учебном стенде можно хранить сообщения в памяти или в файле
    # Простейший вариант — временно сохранить в сессии (не для продакшна)
    msgs = session.get('messages', [])
    msgs.append({"user": session['username'], "text": message})
    session['messages'] = msgs
    return redirect(url_for('chat'))

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True, use_reloader=False)