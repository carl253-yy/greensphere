from flask import Blueprint, jsonify, redirect, render_template, request, send_from_directory, url_for

from .db import get_db

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    return render_template("index.html")


@bp.route("/notes")
def notes():
    notes = get_db().execute("SELECT * FROM notes ORDER BY id DESC").fetchall()
    return render_template("notes.html", notes=notes)


@bp.route("/notes", methods=["POST"])
def add_note():
    title = request.form.get("title", "").strip()
    body = request.form.get("body", "").strip()
    if title:
        db = get_db()
        db.execute("INSERT INTO notes (title, body) VALUES (?, ?)", (title, body))
        db.commit()
    return redirect(url_for("main.index"))


@bp.route("/notes/<int:note_id>/delete", methods=["POST"])
def delete_note(note_id):
    db = get_db()
    db.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    db.commit()
    return redirect(url_for("main.index"))


@bp.route("/health")
def health():
    return jsonify(status="ok")


@bp.route("/newsletter/download")
def download_newsletter():
    return send_from_directory(
        "static/documents",
        "Green-Sphere-Gardens-Newsletter.pdf",
        as_attachment=True,
        download_name="Green Sphere Gardens Newsletter.pdf",
    )
