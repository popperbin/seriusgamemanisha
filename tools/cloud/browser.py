"""Valida en Chromium la Web publicada (menú, versión, partida) y el recorrido INT-04 de depuración."""
import functools
import io
import os
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from PIL import Image, ImageChops, ImageStat
from playwright.sync_api import sync_playwright

BUILD = Path("build")
LOGS = BUILD / "logs"


def thumbnail(image):
    return image.convert("RGB").resize((96, 54), Image.Resampling.LANCZOS)


def wait_change(page, name, previous=None, minimum=6.0):
    """Espera una imagen con contenido (no un lienzo uniforme) distinta de la anterior."""
    deadline = time.monotonic() + 90
    while time.monotonic() < deadline:
        raw = page.screenshot()
        actual = thumbnail(Image.open(io.BytesIO(raw)))
        spread = sum(ImageStat.Stat(actual).stddev) / 3
        delta = 255.0 if previous is None else sum(ImageStat.Stat(ImageChops.difference(actual, previous)).mean) / 3
        if spread > minimum and delta > 4.0:
            (LOGS / f"web-{name}.png").write_bytes(raw)
            print(name, f"contraste={spread:.1f} cambio={delta:.1f}", flush=True)
            return actual
        page.wait_for_timeout(500)
    (LOGS / f"fallo-{name}.png").write_bytes(raw)
    raise AssertionError(f"{name}: contraste={spread:.1f} cambio={delta:.1f}")


def main():
    LOGS.mkdir(parents=True, exist_ok=True)
    handler = functools.partial(SimpleHTTPRequestHandler, directory=BUILD)
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_port}"
    errors = []
    with sync_playwright() as pw, (LOGS / "chromium.log").open("w") as log:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_BIN"), args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        page = browser.new_page(viewport={"width": 1280, "height": 720})
        def record(kind, text):
            print(kind, text, file=log, flush=True)
            if kind in ("error", "pageerror") or "SCRIPT ERROR:" in text:
                errors.append(text)
        page.on("console", lambda msg: record(msg.type, msg.text))
        page.on("pageerror", lambda exc: record("pageerror", str(exc)))
        page.goto(url + "/web/index.html")
        page.locator("#canvas").focus()
        page.locator("#status").wait_for(state="hidden", timeout=120_000)
        badge = page.locator("small", has_text="MATNICHAN")
        assert badge.count() == 1, "falta el identificador de versión visible"
        print("version", badge.inner_text(), flush=True)
        menu = wait_change(page, "menu")
        page.mouse.click(640, 360)
        page.keyboard.press("Enter")
        wait_change(page, "partida", menu)
        # El corredor utiliza el mismo GDScript que la prueba nativa, con asserts activos.
        with page.expect_console_message(predicate=lambda msg: "INT-04 OK" in msg.text, timeout=300_000):
            page.goto(url + "/web-test/index.html")
            page.locator("#status").wait_for(state="hidden")
            page.mouse.click(2, 2)
        browser.close()
        if errors:
            raise RuntimeError(errors)
    server.shutdown()


if __name__ == "__main__":
    main()
