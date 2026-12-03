"""Renderiza cada .html de una carpeta a .jpg 1080x1350 (o el tamaño del body).
Uso: python3 render.py posts/2026-12-03-pm
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image

folder = Path(sys.argv[1]).resolve()
pages = sorted(folder.glob("*.html"))
assert pages, f"no hay .html en {folder}"

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1080, "height": 1350})
    for html in pages:
        page.goto(html.as_uri(), wait_until="load")
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(600)
        w, h = page.evaluate("[document.body.scrollWidth, document.body.scrollHeight]")
        page.set_viewport_size({"width": w, "height": h})
        out = html.with_suffix(".jpg")
        page.screenshot(path=str(out), type="jpeg", quality=92)
        # Instagram: JPEG, <= 8 MB, ratio entre 4:5 y 1.91:1 (historias 9:16)
        im = Image.open(out)
        assert im.format == "JPEG" and out.stat().st_size < 8_000_000, out
        print(out.name, im.size, f"{out.stat().st_size // 1024} KB")
    browser.close()
