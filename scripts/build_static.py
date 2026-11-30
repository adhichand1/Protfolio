"""Pre-render the Django portfolio into a static site for Netlify.

Netlify serves static files and has no Python runtime for a Django server.
The portfolio's only page (`website.views.home`) builds its content from
in-code data and never touches the database, so it can be rendered once at
build time.

Output (default: ./dist):
    dist/index.html   - the rendered home page
    dist/static/...   - collected static assets (CSS, JS, images, CV PDF)
"""

import os
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PROJECT_DIR = REPO_ROOT / "portfolio"
OUT_DIR = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else REPO_ROOT / "dist"

sys.path.insert(0, str(PROJECT_DIR))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "portfolio.settings")
# Render as production would.
os.environ.setdefault("DEBUG", "False")

import django  # noqa: E402

django.setup()

from django.conf import settings  # noqa: E402
from django.core.management import call_command  # noqa: E402
from django.test import Client  # noqa: E402

if OUT_DIR.exists():
    shutil.rmtree(OUT_DIR)
OUT_DIR.mkdir(parents=True)

# Collect static assets (the admin isn't served, so its assets are skipped).
call_command("collectstatic", interactive=False, clear=True, verbosity=0, ignore_patterns=["admin"])
static_url = settings.STATIC_URL.strip("/")
shutil.copytree(settings.STATIC_ROOT, OUT_DIR / static_url)
print(f"Copied static files to {OUT_DIR / static_url}")

# Render pages through the full Django request/response stack.
PAGES = {"/": "index.html"}
client = Client(HTTP_HOST="localhost")
for url, filename in PAGES.items():
    response = client.get(url)
    if response.status_code != 200:
        sys.exit(f"Rendering {url} failed with HTTP {response.status_code}")
    (OUT_DIR / filename).write_bytes(response.content)
    print(f"Rendered {url} -> {filename}")
