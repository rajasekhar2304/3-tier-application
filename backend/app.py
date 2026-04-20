from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="db",
    user="root",
    password="password",
    database="employees"
)

@app.route('/employees', methods=['GET'])
def get_employees():
    cursor = db.cursor()
    cursor.execute("SELECT * FROM emp")
    return jsonify(cursor.fetchall())

@app.route('/employees', methods=['POST'])
def add_employee():
    data = request.json
    cursor = db.cursor()
    cursor.execute("INSERT INTO emp (name) VALUES (%s)", (data['name'],))
    db.commit()
    return "Added", 201

app.run(host='0.0.0.0', port=5000)