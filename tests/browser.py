from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright

server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory="site"))
Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_port}/"
with sync_playwright() as pw:
    for engine in (pw.chromium, pw.webkit, pw.firefox):
        browser = engine.launch()
        for width in (320, 393, 1280):
            page = browser.new_page(viewport={"width": width, "height": 844}, has_touch=width < 500)
            requests, errors = [], []
            page.on("request", lambda req: requests.append(req.url))
            page.on("pageerror", lambda error: errors.append(error))
            assert page.goto(url).ok
            assert page.locator("em").count() == 25
            assert page.get_by_role("heading", name="Security dashboard").is_visible()
            coverage = page.get_by_role("region", name="Evidence coverage")
            assert coverage.is_visible()
            assert "28 of 56 checks assessed" in coverage.inner_text()
            toggle = page.get_by_role("checkbox")
            if width < 500:
                toggle.tap()
            else:
                page.keyboard.press("Tab")
                page.keyboard.press("Space")
            assert toggle.is_checked()
            assert page.locator("body").evaluate("e => getComputedStyle(e).backgroundColor") == "rgb(22, 23, 28)"
            for item in page.locator("summary").all():
                if width < 500:
                    item.tap()
                else:
                    item.click()
                assert item.evaluate("e => e.parentElement.open")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            assert not errors and set(requests) == {url, url+"style.css"}
            page.close()
            print(engine.name, width, "passed")
        browser.close()
server.shutdown()
