import os
from flask import Flask, jsonify, request
from flask_cors import CORS
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv
    
load_dotenv()

app = Flask(__name__)
CORS(app)  # enable CORS

def get_db_connection():
    return psycopg2.connect(
        host = os.getenv("DB_HOST"),
        database = os.getenv("DB_NAME"),
        user = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD"),
        port = os.getenv("DB_PORT")
    )

# Get All Todos
@app.route('/api/v1/todos', methods = ['GET'])
def get_todos():
    try:
        postgress = get_db_connection()
        cursor = postgress.cursor(cursor_factory = RealDictCursor)

        cursor.execute("SELECT * FROM todos")
        todos = cursor.fetchall()

        return jsonify(todos), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        postgress.close()

# Get Todo by ID
@app.route('/api/v1/todos/<id>', methods = ['GET'])
def get_todo_by_id(id):
    try:
        postgress = get_db_connection()
        cursor = postgress.cursor(cursor_factory = RealDictCursor)

        cursor.execute("SELECT * FROM todos where id = %s", (id,))
        todos = cursor.fetchall()
        

        return jsonify(todos), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        postgress.close()

# DELETE Todo by ID
@app.route('/api/v1/todos/<id>', methods = ['DELETE'])
def delete_todo_by_id(id):
    try:
        postgress = get_db_connection()
        cursor = postgress.cursor(cursor_factory = RealDictCursor)

        cursor.execute("DELETE FROM todos where id = %s", (id,))
        postgress.commit()

        return jsonify('Delete Successfully!'), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        postgress.close()

# Create a new Todo
@app.route('/api/v1/todos', methods = ['POST'])
def create_todo():
    try:
        postgress = get_db_connection()
        cursor = postgress.cursor(cursor_factory = RealDictCursor)

        title = request.json['title']
        description = request.json['description']

        cursor.execute("INSERT INTO todos (title, description) VALUES (%s, %s) RETURNING *", (title, description))
        new_todo = cursor.fetchone()
        postgress.commit()

        return jsonify(new_todo), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        postgress.close()

# Update a Todo by ID
@app.route('/api/v1/todos/<id>', methods = ['PUT'])
def update_todo_by_id(id):
    try:
        postgress = get_db_connection()
        cursor = postgress.cursor(cursor_factory = RealDictCursor)

        title = request.json['title']
        description = request.json['description']

        cursor.execute("UPDATE todos SET title = %s, description = %s WHERE id = %s RETURNING *", (title, description, id))
        updated_todo = cursor.fetchone()
        postgress.commit()

        return jsonify(updated_todo), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        postgress.close()

if __name__ == '__main__':
    app.run(debug = True, host='0.0.0.0', port = 8000)

