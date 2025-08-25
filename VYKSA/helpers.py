import sqlite3

conn = sqlite3.connect('user.db')
cur = conn.cursor()

cur.execute('''CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
first_name TEXT,
last_name TEXT,
id_user INTEGER,
time_user TEXT
);''')

conn.commit()

def add_data(id_user, name, surname, user_time):
    """Добавление в базу данных id-пользователя, имени, фамилии, времени пользователя"""
    cur.execute('INSERT INTO users(id_user, first_name, last_name, time_user) VALUES (?, ?, ?, ?)', [id_user, name, surname, user_time])
    conn.commit()

def all_id():
    """ID всех пользователей из бд"""
    res = cur.execute('SELECT id_user FROM users').fetchall()
    return [row[0] for row in res]

def all_time(user_id):
    """Возвращает время пользователя из бд по его ID"""
    res = cur.execute('SELECT time_user FROM users WHERE id_user = ?', [user_id]).fetchone()[0]
    return res

def upd_time(new_time, user_id):
    """Обновляет время по ID"""
    cur.execute('UPDATE users SET time_user = ? WHERE id_user = ?', [new_time, user_id])
    conn.commit()
