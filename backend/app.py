
from flask import Flask, jsonify, request
from prometheus_flask_exporter import PrometheusMetrics
import os
import json
import psycopg2
import redis

app = Flask(__name__)

# Monitoring Prometheus
metrics = PrometheusMetrics(app)


def db():
    return psycopg2.connect(
        host="db",
        dbname=os.getenv("DB_NAME", "blog"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "haslo123")
    )


def cache():
    return redis.Redis(
        host="cache",
        port=6379,
        decode_responses=True
    )


def get_posts_from_db():
    conn = db()
    cur = conn.cursor()

    cur.execute("SELECT id, title, content FROM posts ORDER BY id DESC")

    result = [
        {"id": row[0], "title": row[1], "content": row[2]}
        for row in cur.fetchall()
    ]

    cur.close()
    conn.close()
    return result


@app.get("/api/posts")
def posts():
    r = cache()
    saved = r.get("posts")

    if saved:
        return jsonify({
            "source": "Redis",
            "posts": json.loads(saved)
        })

    result = get_posts_from_db()
    r.setex("posts", 60, json.dumps(result))
    return jsonify({
        "source": "PostgreSQL",
        "posts": result
    })


@app.post("/api/posts")
def add_post():
    data = request.get_json(silent=True) or {}

    title = data.get("title", "").strip()
    content = data.get("content", "").strip()
    if not title or not content:
        return jsonify({"error": "Wpisz tytul i tresc"}), 400

    conn = db()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO posts (title, content) VALUES (%s, %s)",
        (title, content)
    )

    conn.commit()
    cur.close()
    conn.close()
    cache().delete("posts")

    return jsonify({"message": "Dodano ogloszenie"}), 201


@app.delete("/api/posts/<int:post_id>")
def delete_post(post_id):
    conn = db()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM posts WHERE id = %s",
        (post_id,)
    )

    deleted = cur.rowcount

    conn.commit()
    cur.close()
    conn.close()

    cache().delete("posts")

    if not deleted:
        return jsonify({"error": "Nie znaleziono ogloszenia"}), 404

    return jsonify({"message": "Usunieto ogloszenie"})

@app.get("/api/search")
def search_posts():
    query = request.args.get("q", "").strip()

    conn = db()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT id, title, content
        FROM posts
        WHERE title ILIKE %s OR content ILIKE %s
        ORDER BY id DESC
        """,
        (f"%{query}%", f"%{query}%")
    )
    result = [
        {"id": row[0], "title": row[1], "content": row[2]}
        for row in cur.fetchall()
    ]

    cur.close()
    conn.close()
    return jsonify({"posts": result})

@app.get("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
