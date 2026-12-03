"""Render the Flask site to static HTML for Netlify.

Netlify serves static files from the publish directory (``public``) and does not
run a Flask server, so this script renders the home page template into
``public/index.html``. Static assets are already mirrored in ``public/static``.

Usage: python build_static.py [output_dir]
"""
import shutil
import sys
from pathlib import Path

from app import create_app
from config import Config

ROOT = Path(__file__).resolve().parent
SITE_URL = "https://greenspheregarden.netlify.app"


class StaticConfig(Config):
    DATABASE = ":memory:"


def main(output_dir: Path) -> None:
    app = create_app(StaticConfig)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Keep public/static in sync with the source assets in app/static.
    static_out = output_dir / "static"
    if static_out.resolve() != (ROOT / "app" / "static").resolve():
        shutil.copytree(ROOT / "app" / "static", static_out, dirs_exist_ok=True)

    with app.test_client() as client:
        response = client.get("/", base_url=SITE_URL)
        if response.status_code != 200:
            raise SystemExit(f"Rendering / failed with status {response.status_code}")
        (output_dir / "index.html").write_bytes(response.data)

    print(f"Wrote {output_dir / 'index.html'}")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "public")
