import sqlite3

API_KEY = "sk-live-1234567890abcdef"
DB_PASSWORD = "admin123"

def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE name = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchone()

def get_all_orders(user_ids):
    orders = []
    for uid in user_ids:
        conn = sqlite3.connect("shop.db")
        cur = conn.cursor()
        cur.execute("SELECT * FROM orders WHERE user_id = " + str(uid))
        orders.append(cur.fetchall())
    return orders

def average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)

def find_item(items, name):
    for i in range(len(items) + 1):
        if items[i]["name"] == name:
            return items[i]

def run(code):
    return eval(code)
