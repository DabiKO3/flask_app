from flask import Flask, render_template, request, redirect, url_for
from flaskext.mysql import MySQL
import math

app = Flask(__name__)


# --- MySQL config ---
mysql = MySQL()
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'Dabi23112005!'
app.config['MYSQL_DATABASE_DB'] = 'course_db'
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
mysql.init_app(app)

# -------------------- HOME --------------------
@app.route("/")
def index():
    return render_template("index.html")

# -------------------- ANIMATIONS --------------------
@app.route("/animations")
def animations():
    page = request.args.get('page', 1, type=int)
    per_page = 10
    offset = (page - 1) * per_page

    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM Animations")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT * FROM Animations LIMIT %s OFFSET %s", (per_page, offset))
    rows = cursor.fetchall()

    total_pages = math.ceil(total / per_page)
    return render_template("animations.html", animations=rows, page=page, total_pages=total_pages)

@app.route("/animations/create", methods=["GET", "POST"])
def animation_create():
    if request.method == "POST":
        # отримаємо дані з форми
        anim_type = request.form.get("type")
        if anim_type not in ["film","series"]:
            anim_type = "film"  # default
        
        data = (
            request.form.get("title"),
            request.form.get("original_title"),
            anim_type,
            request.form.get("release_year") or None,
            request.form.get("duration_minutes") or None,
            request.form.get("description"),
            request.form.get("studio"),
            request.form.get("age_rating"),
            request.form.get("rating") or None,
            request.form.get("genres"),
            request.form.get("platforms"),
            request.form.get("directors")
        )
        conn = mysql.connect()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Animations
            (title, original_title, type, release_year, duration_minutes, description, studio, age_rating, rating, genres, platforms, directors)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, data)
        conn.commit()
        return redirect(url_for("animations"))
    return render_template("animation_create.html")

@app.route("/animations/edit/<int:id>", methods=["GET", "POST"])
def animation_edit(id):
    conn = mysql.connect()
    cursor = conn.cursor()
    if request.method == "POST":
        data = {key: request.form.get(key) for key in [
            'title','original_title','type','release_year','duration_minutes','description',
            'studio','age_rating','rating','genres','platforms','directors'
        ]}
        cursor.execute("""
            UPDATE Animations SET 
            title=%s, original_title=%s, type=%s, release_year=%s, duration_minutes=%s,
            description=%s, studio=%s, age_rating=%s, rating=%s, genres=%s, platforms=%s, directors=%s
            WHERE id=%s
        """, (*data.values(), id))
        conn.commit()
        return redirect(url_for("animations"))
    cursor.execute("SELECT * FROM Animations WHERE id=%s", (id,))
    anim = cursor.fetchone()
    return render_template("animation_edit.html", anim=anim)

@app.route("/animations/delete/<int:id>")
def animation_delete(id):
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Animations WHERE id=%s", (id,))
    conn.commit()
    return redirect(url_for("animations"))

# -------------------- NEWS --------------------
@app.route("/news")
def news_list():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM News ORDER BY created_at DESC")
    news = cursor.fetchall()
    return render_template("news_list.html", news=news)
@app.route("/news/create", methods=["GET", "POST"])
def news_create():
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]
        conn = mysql.connect()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO News (title, content) VALUES (%s, %s)", (title, content))
        conn.commit()
        return redirect(url_for("news_list"))
    return render_template("news_create.html")

@app.route("/news/edit/<int:id>", methods=["GET", "POST"])
def news_edit(id):
    conn = mysql.connect()
    cursor = conn.cursor()
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]
        cursor.execute("UPDATE News SET title=%s, content=%s WHERE id=%s", (title, content, id))
        conn.commit()
        return redirect(url_for("news_list"))
    cursor.execute("SELECT * FROM News WHERE id=%s", (id,))
    news = cursor.fetchone()
    return render_template("news_edit.html", news=news)

@app.route("/news/delete/<int:id>")
def news_delete(id):
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM News WHERE id=%s", (id,))
    conn.commit()
    return redirect(url_for("news_list"))

if __name__ == "main":
    app.run(debug=True)