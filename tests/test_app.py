import pytest

from app import create_app
from config import TestConfig


@pytest.fixture
def client(tmp_path):
    class Cfg(TestConfig):
        DATABASE = str(tmp_path / "test.sqlite")

    return create_app(Cfg).test_client()


def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}


def test_homepage_contains_organization_information(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Green Sphere Gardens" in response.data
    assert b"Growing greener schools" in response.data
    assert b"22" in response.data
    assert b'id="programs"' in response.data
    assert b'id="get-involved"' in response.data
    assert b'id="gallery"' in response.data
    assert b"Onion nursery and bulb onion production" in response.data
    assert b"greensphere001@gmail.com" in response.data
    assert b"images/founder-fredrick-onyango.jpg" in response.data
    assert b"document-gallery/project-photo-01.jpg" in response.data
    assert b"Fredrick Onyango" in response.data
    assert b"Public participation professional" in response.data


def test_homepage_slideshow_and_gallery_include_all_captions(client):
    response = client.get("/")
    page = response.data
    slideshow = page.split(b'<div class="hero-slides">', 1)[1].split(b"</div>", 1)[0]
    gallery = page.split(b'id="gallery"', 1)[1].split(b"</section>", 1)[0]
    expected_images = tuple(
        f"document-gallery/project-photo-{index:02}.jpg".encode()
        for index in range(1, 58)
    )

    assert slideshow.count(b"data-carousel-slide") == 58
    assert b"founder-fredrick-onyango.jpg" in slideshow
    assert b"green-sphere-logo.jpg" not in slideshow
    for image in expected_images:
        assert image in slideshow
    assert b'aria-label="58 of 58"' in slideshow
    assert gallery.count(b'<figure class="gallery-card">') == len(expected_images)
    assert b"green-sphere-logo.jpg" not in gallery
    assert b"founder-fredrick-onyango.jpg" not in gallery
    for image in expected_images:
        assert image in gallery
    for figure in gallery.split(b"<figure ")[1:]:
        assert figure.index(b"<figcaption>") < figure.index(b"<img ")


def test_document_photos_and_founder_portrait_are_served(client):
    filenames = ["founder-fredrick-onyango.jpg"]
    filenames.extend(f"document-gallery/project-photo-{index:02}.jpg" for index in range(1, 58))

    for filename in filenames:
        response = client.get(f"/static/images/{filename}")

        assert response.status_code == 200
        assert response.mimetype == "image/jpeg"
        assert response.data.startswith(b"\xff\xd8\xff")


def test_uploaded_slideshow_photos_are_served(client):
    for filename in (
        "mango-harvest.jpg",
        "fruit-tree-seedlings.jpg",
        "garden-bed-preparation.jpg",
    ):
        response = client.get(f"/static/images/{filename}")

        assert response.status_code == 200
        assert response.mimetype == "image/jpeg"
        assert response.data.startswith(b"\xff\xd8\xff")


def test_add_and_delete_note(client):
    client.post("/notes", data={"title": "Hello", "body": "World"})
    assert b"Hello" in client.get("/notes").data
    client.post("/notes/1/delete")
    assert b"Hello" not in client.get("/notes").data
