import tkinter as tk
import pymysql

root = tk.Tk()

def classify_message():
  # Get the selected message
  message = messages.pop(0)

  # Show the classification options
  spam_radio = tk.Radiobutton(root, text="Spam", value="spam")
  ham_radio = tk.Radiobutton(root, text="Ham", value="ham")
  promotional_radio = tk.Radiobutton(root, text="Promotional", value="promotional")
  phishing_radio = tk.Radiobutton(root, text="Phishing", value="phishing")
  other_radio = tk.Radiobutton(root, text="Other", value="other")

  # Pack the radio buttons
  spam_radio.pack()
  ham_radio.pack()
  promotional_radio.pack()
  phishing_radio.pack()
  other_radio.pack()

  # Create a button to submit the classification
  submit_button = tk.Button(root, text="Classify Message", command=classify_message)
  submit_button.pack()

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
cursor.execute("SELECT message FROM message_classification")
for row in cursor:
  messages.append(row)

# Create a label to display the messages
label = tk.Label(root, text="Messages")
label.pack()

# Create a button to classify a message
classify_button = tk.Button(root, text="Classify Message", command=classify_message)
classify_button.pack()

# Start the main loop
root.mainloop()