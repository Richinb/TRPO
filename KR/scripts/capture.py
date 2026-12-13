"""Record the verified demo using a browser on the CI runner."""
import os
from pathlib import Path
from shutil import which

from playwright.sync_api import sync_playwright

base = f"http://127.0.0.1:{os.getenv('WEB_PORT', '8010')}"
results = Path("results")
results.mkdir(exist_ok=True)
with sync_playwright() as pw:
    executable = which("google-chrome") or which("chromium")
    browser = pw.chromium.launch(executable_path=executable, args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1120, "height": 700})
    page.goto(base)
    for title, author in [("Не работает принтер в аудитории 204", "Анна"),
                          ("Настроить проектор в аудитории 310", "Иван")]:
        page.get_by_label("Тема обращения").fill(title)
        page.get_by_label("Заявитель").fill(author)
        page.get_by_role("button", name="Добавить").click()
        page.get_by_text(title, exact=True).wait_for()
    printer = page.locator("article").filter(has_text="Не работает принтер")
    printer.get_by_role("button", name="Закрыть").click()
    printer.get_by_text("Закрыта", exact=True).wait_for()
    page.screenshot(path=str(results / "journal.png"))
