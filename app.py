# import sqlite3
# from flask import Flask, render_template, request, redirect, jsonify
# from datetime import datetime, timedelta
# from discord_webhook import DiscordWebhook
#
# app = Flask(__name__)
#
# my_discord_webhook = ("https://discord.com/api/webhooks/1384943606812377098/IC-Rs7Q_RyoHNCBy-MAfI7Gpshb92yC"
#                       "-34lZrAAGjwwPG4v7cBZPfKO0w_30zKIeNi0A")
#
#
# def connect_to_db():
#     conn = sqlite3.connect("discord.db")
#     conn.row_factory = sqlite3.Row
#     return conn
#
#
# def create_db():
#     conn = connect_to_db()
#     cursor = conn.cursor()
#     cursor.execute(''' CREATE TABLE IF NOT EXISTS message (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         username VARCHAR(15),
#         content TEXT NOT NULL,
#         timestamp DATATIME)
#     ''')
#
#     conn.commit()
#     conn.close()
#
#
# def send_message_to_discord(text):
#     webhook = DiscordWebhook(url=my_discord_webhook, content=text)
#     webhook.execute()
#
#
# def save_to_db(username, content, ):
#     conn = connect_to_db()
#     cursor = conn.cursor()
#     cursor.execute(''' INSERT INTO messages VALUES (username, content) (?, ?) ''')
#     conn.commit()
#     conn.close()
#     return render_template("index.html", )
#
#
# @app.route('/send_message', methods=['POST'])
# def send_message():
#     try:
#         data = request.get_json()
#         if not data or 'content' not in data or not data['content']:
#             return jsonify({"status": "error",
#                             "message": "Missing or empty content in request body."}), 400
#         text = data['content']
#
#         send_message_to_discord(text)
#
#         return jsonify({"status": "success",
#                         "message": "Message received and processed."}), 200
#     except Exception as e:
#         return jsonify({"status": "error", "message": str(e)}), 500
#
#
# @app.route('/')
# def index():
#     return render_template("index.html")
#
#
# if __name__ == "__main__":
#     create_db()
#     app.run(debug=True)
