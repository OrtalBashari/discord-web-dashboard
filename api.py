import sqlite3
from flask import Flask, request, render_template, redirect, jsonify
from discord_webhook import DiscordWebhook
from datetime import datetime, timedelta
import bcrypt

app = Flask(__name__)

my_discord_webhook = "https://discord.com/api/webhooks/1386078819949215794/CQAKU3Aa9FC-htnXkA9khgugiqfYmTMVX2lyoTL5_O2ySM-LHFWr02Z5jHk78VJMUy_e"


def connect_to_db():
    conn = sqlite3.connect("discord.db")
    conn.row_factory = sqlite3.Row
    return conn


def create_db():
    conn = connect_to_db()
    cursor = conn.cursor()
    cursor.execute(''' CREATE TABLE IF NOT EXISTS message (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username VARCHAR(20), 
                content TEXT NOT NULL, 
                timestamp TEXT)
    ''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username VARCHAR(20) UNIQUE NOT NULL,
                email VARCHAR(50), 
                password_hash TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP)
                ''')
    conn.commit()
    conn.close()


def send_message_to_discord(text):
    Discord_Webhook = DiscordWebhook(url=my_discord_webhook, content=text)
    Discord_Webhook.execute()


def save_in_db(text):
    conn = connect_to_db()
    cursor = conn.cursor()
    username = "AnonymousUser"
    timestamp = datetime.now().isoformat()
    cursor.execute(''' INSERT INTO message (username, content, timestamp) VALUES
                    (?, ?, ?)''', (username, text, timestamp))
    conn.commit()
    conn.close()


@app.route('/send-message', methods=['POST'])
def send_message():
    try:
        data = request.get_json()

        if not data or 'content' not in data or not data['content']:
            return jsonify({"status": "error",
                            "message": "Missing or empty content."}), 400
        text = data['content']
        send_message_to_discord(text)
        save_in_db(text)
        return jsonify({"status": "success",
                        "message": "Message received and processed."}), 200

    except Exception as e:
        return jsonify({"status": "error",
                        "message": str(e)}), 500


@app.route('/get-messages', methods=['GET'])
def get_message():
    try:
        conn = connect_to_db()
        cursor = conn.cursor()
        time_30_min_ago = datetime.now() - timedelta(minutes=30)
        cursor.execute(''' SELECT * FROM message WHERE timestamp >= (?) ''', (time_30_min_ago.isoformat(),))
        rows = cursor.fetchall()
        conn.close()

        message_list = []
        for row in rows:
            message_list.append(dict(row))
        return jsonify({"status": "success", "message": message_list}), 200

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route('/delete-message')
def delete_message():
    return


@app.route('/add-user', methods=['POST'])
def add_user():
    data = request.get_json()
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')

    if not username or not password:
        return jsonify({"status": "error", "message": "Missing username or password"}), 400

    password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    conn = connect_to_db()
    cursor = conn.cursor()
    try:
        cursor.execute(''' INSERT INTO users (username, email, password_hash) VALUES
                    (?, ?, ?) ''', (username, email, password_hash))
        conn.commit()
        return jsonify({"status": "success", "message": "User added."}), 200

    except sqlite3.IntegrityError:
        return jsonify({"status": "error", "message": "Username already exists."}), 409

    finally:
        conn.close()


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/register')
def regi():
    return render_template("register.html")


if __name__ == "__main__":
    create_db()
    app.run(debug=True)
