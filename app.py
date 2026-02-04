from flask import Flask, render_template, request
import mysql.connector
from mysql.connector import Error
import time

app = Flask(__name__)

# -------------------------------
# MySQL Connection (with retry)
# -------------------------------
def get_db_connection():
    while True:
        try:
            connection = mysql.connector.connect(
                host="mysql",      # docker-compose service name
                user="root",
                password="root",
                database="flaskdb"
            )
            return connection
        except Error:
            print("Waiting for MySQL...")
            time.sleep(3)

db = get_db_connection()
cursor = db.cursor()

# -------------------------------
# Create table if not exists
# -------------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS user_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    data VARCHAR(255) NOT NULL
)
""")
db.commit()

# -------------------------------
# Routes
# -------------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        user_input = request.form.get("data")

        if user_input:
            # Show in backend terminal
            print("User Input:", user_input)

            # Insert into DB
            cursor.execute(
                "INSERT INTO user_data (data) VALUES (%s)",
                (user_input,)
            )
            db.commit()

    # Fetch all data to show on UI
    cursor.execute("SELECT data FROM user_data ORDER BY id DESC")
    all_data = cursor.fetchall()

    return render_template("index.html", data=all_data)

# -------------------------------
# Run App
# -------------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
