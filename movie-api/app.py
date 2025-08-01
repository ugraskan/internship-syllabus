from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)


def get_db_connection():
    conn = sqlite3.connect("movies.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():
    return "Movie API is working!"


@app.route("/movies", methods=["GET"])
def get_movies():
    year = request.args.get("year")
    conn = get_db_connection()
    query = "SELECT id,title, year FROM movies WHERE year = ? ORDER BY year"
    query2 = "SELECT id,title, year FROM movies ORDER BY year"

    if year:
        movies = conn.execute(query, (year,)).fetchall()
    else:
        movies = conn.execute(query2).fetchall()
    conn.close()
    return jsonify([dict(row) for row in movies])


@app.route("/movies", methods=["POST"])
def add_movie():
    data = request.get_json()

    title = data.get("title")
    year = data.get("year")
    query = "INSERT INTO movies(title,year) VALUES (?,?)"

    if not title or not year:
        return jsonify({"error": "title ve year alanlari zorunludur."}), 400

    conn = sqlite3.connect("movies.db")
    cur = conn.cursor()

    cur.execute(query, (title, year))
    conn.commit()
    conn.close()
    return jsonify({"message": f"'{title}' filmi eklendi."}), 201


@app.route("/movies", methods=["DELETE"])
def delete_movies_by_query():
    year = request.args.get("year")
    query = "DELETE FROM movies WHERE year = ?"
    if not year:
        return jsonify({"error": "year query parametre olarak zorunludur."}), 400
    conn = sqlite3.connect("movies.db")
    cur = conn.cursor()

    cur.execute(query, (year,))
    deleted_count = cur.rowcount
    conn.commit()
    conn.close()
    return jsonify({"message": f"{deleted_count} film silindi."})


@app.route("/movies/<int:year>", methods=["DELETE"])
def delete_movies_by_path(year):
    conn = sqlite3.connect("movies.db")
    cur = conn.cursor()

    cur.execute("DELETE FROM movies WHERE year = ?", (year,))
    deleted_count = cur.rowcount
    conn.commit()
    conn.close()

    return jsonify({"message": f"{deleted_count} film silindi."})


@app.route("/search", methods=["GET"])
def search_movies():
    title_query = request.args.get("title")
    query = "SELECT title, year FROM movies WHERE title LIKE ? ORDER BY year"

    if not title_query:
        return jsonify({"error": "title query parametresi zorunludur."}), 400

    conn = sqlite3.connect("movies.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    like_pattern = f"%{title_query}%"

    cur.execute(query, (like_pattern,))
    rows = cur.fetchall()
    conn.close()

    result = [dict(row) for row in rows]

    return jsonify(result)

@app.route("/movies/<int:id>", methods=["PUT"])
def update_movie(id):
    data = request.get_json()
    title = data.get("title")
    year = data.get("year")

    if not title or not year:
        return jsonify({"error": "title ve year zorunludur"}), 400

    conn = get_db_connection()
    conn.execute("UPDATE movies SET title = ?, year = ? WHERE id = ?", (title, year, id))
    conn.commit()
    conn.close()

    return jsonify({"message": "Film guncellendi."})

if __name__ == "__main__":
    app.run(debug=True)
