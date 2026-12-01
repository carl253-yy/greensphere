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
    assert b"greensphere001@gmail.com" in response.data
    assert b"images/mango-harvest.jpg" in response.data
    assert b"images/fruit-tree-seedlings.jpg" in response.data
    assert b"Fredrick Onyango" in response.data
    assert b"Public participation professional" in response.data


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
