from pathlib import Path

from flask import Blueprint, jsonify, redirect, render_template, request, send_from_directory, url_for

from .db import get_db

bp = Blueprint("main", __name__)

PROJECT_PHOTO_CAPTIONS = (
    (1, 4, "Green Sphere members in a training workshop."),
    (5, 14, "Community farming and planting at Eunice Farm."),
    (15, 21, "Crop growing and harvesting at Green Sphere Gardens."),
    (22, 28, "Permaculture beds prepared for bulb onions."),
    (29, 34, "Green Sphere Gardens site gate installation."),
    (35, 40, "Green Sphere Gardens planning meeting."),
    (41, 47, "Onion nursery and bulb onion production."),
    (48, 57, "Earthworms added to improve soil at Eunice Farm."),
    (58, 61, "Bulb onions transplantation."),
    (62, 68, "First day after transplantation and training on bulb onions caring and management."),
    (69, 70, "Blue harvest used in bulb onions, organic method that is environmental friendly."),
    (71, 71, "Another bed in construction for more bulb onions."),
    (72, 81, "Permaculture and regenerative training."),
    (82, 82, "At ICIPE Mbita, demonstrating black soldier fly and push-pull mechanisms."),
)


def _project_photos():
    gallery_dir = Path(__file__).resolve().parent / "static" / "images" / "document-gallery"
    image_paths = sorted(gallery_dir.glob("project-photo-*.jpg"))
    if not image_paths:
        raise FileNotFoundError(f"No project photos found in {gallery_dir}")

    photos = []
    for index, image_path in enumerate(image_paths, start=1):
        caption = next(
            (text for start, end, text in PROJECT_PHOTO_CAPTIONS if start <= index <= end),
            f"Green Sphere Gardens project photo {index}.",
        )
        photos.append(
            {
                "filename": image_path.relative_to(Path(__file__).resolve().parent / "static").as_posix(),
                "caption": caption,
                "alt": f"{caption} Photo {index}.",
            }
        )
    return photos


@bp.route("/")
def index():
    return render_template("index.html", project_photos=_project_photos())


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
