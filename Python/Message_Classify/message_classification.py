import tkinter as tk
import pymysql
from flask import Flask, render_template

app = Flask(__name__)

app.config["TEMPLATES_FOLDER"] = "templates"

@app.route("/")
def index():
  # Create a MySQL connection
  db = pymysql.connect(
    host="localhost",
    user="root",
    password="pilot1940",
    db="pc_exp_work"
  )

  # Select the message_classification database
  db.select_db("pc_exp_work")

  # Create a list to store the messages
  messages = []

  # Retrieve the messages from the database
  cursor = db.cursor()
  cursor.execute("SELECT * FROM message_classification")
  for row in cursor:
    messages.append(row)

  return render_template("index.html", messages=messages)

if __name__ == "__main__":
  app.run(debug=False)