"""Validate the shipped Web menu and the debug INT-02 export in Chromium."""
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
SCREENS = ["menu", "intro", "exterior"]


def thumbnail(image):
    return image.convert("RGB").resize((96, 54), Image.Resampling.LANCZOS)


def compare(page, name):
    references = {key: thumbnail(Image.open(f"docs/int-02/capturas/{key}.png")) for key in SCREENS}
    deadline = time.monotonic() + 60
    while time.monotonic() < deadline:
        raw = page.screenshot()
        actual = thumbnail(Image.open(io.BytesIO(raw)))
        errors = {key: sum(ImageStat.Stat(ImageChops.difference(actual, ref)).mean) / 3
                  for key, ref in references.items()}
        if min(errors, key=errors.get) == name and errors[name] < 22:
            (LOGS / f"web-{name}.png").write_bytes(raw)
            print(name, errors, flush=True)
            return
        page.wait_for_timeout(400)
    (LOGS / f"fallo-{name}.png").write_bytes(raw)
    raise AssertionError(f"{name}: {errors}")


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
        for name in SCREENS:
            compare(page, name)
            if name != "exterior":
                page.keyboard.press("Enter")
        # El corredor utiliza el mismo GDScript que la prueba nativa, con asserts activos.
        with page.expect_console_message(predicate=lambda msg: "INT-02 OK" in msg.text, timeout=300_000):
            page.goto(url + "/web-test/index.html")
            page.locator("#status").wait_for(state="hidden")
            page.mouse.click(2, 2)
        browser.close()
        if errors:
            raise RuntimeError(errors)
    server.shutdown()


if __name__ == "__main__":
    main()
