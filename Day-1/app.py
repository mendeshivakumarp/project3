from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# DB connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Shiva123",
    database="FLASK1"
)

# Home
@app.route('/')
def home():
         return render_template('index.html')

# Form submit
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    description = request.form['description']

    cursor = db.cursor()

    query = "INSERT INTO users (name, description) VALUES (%s, %s)"
    values = (name, description)

    cursor.execute(query, values)
    db.commit()

    return "Data inserted successfully!"

# Run
if __name__ == "__main__":
    app.run(debug=True)