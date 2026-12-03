# Green Sphere Gardens

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python run.py
```

The local website runs at http://127.0.0.1:5000. Run tests with `python -m pytest`.

## Deploy to Vercel

The project includes a Flask entrypoint in `index.py`, uses Python 3.12, and
publishes static assets from `public/static`.

For a temporary public deployment, run this from the project directory:

```powershell
npx vercel@latest deploy --temporary
```

Vercel prints a live URL and a claim URL. Keep the claim URL private. Temporary
deployments expire; open the claim URL and connect the GitHub repository to keep
the site and enable deployments from future pushes.

## Structure
- `index.py` – Vercel Flask entrypoint
- `run.py` – local development entry point
- `config.py` – settings (environment variables: `SECRET_KEY`, `DATABASE`)
- `app/` – application factory, routes, database helper, templates and source static assets
- `public/static/` – assets served by Vercel's CDN
- `tests/` – pytest tests


## Deploy to Netlify

Netlify does not run Flask servers, so `netlify.toml` runs `python build_static.py`
at build time to render the home page into `public/index.html`, and publishes the
`public/` folder. The `/newsletter/download` link redirects to the PDF in
`public/static/documents`. The `/notes` demo needs a running Flask server and
SQLite, so it is not part of the Netlify site.
