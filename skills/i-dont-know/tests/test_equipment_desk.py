"""Exercise a skill-guided prototype using Chromium and an emulated Android phone."""

import os
import re
import unittest
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = (ROOT / "assets/equipment-desk.html").as_uri()
INSPECT = (ROOT / "scripts/inspect-ui.js").read_text(encoding="utf-8")


def luminance(rgb):
    values = [float(n) / 255 for n in re.findall(r"[\d.]+", rgb)[:3]]
    linear = [n / 12.92 if n <= .04045 else ((n + .055) / 1.055) ** 2.4 for n in values]
    return sum(a * b for a, b in zip(linear, (.2126, .7152, .0722)))


class DeskTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.driver = sync_playwright().start()
        cls.browser = cls.driver.chromium.launch(executable_path=os.getenv("BROWSER_EXECUTABLE"))

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.driver.stop()

    def open_example(self, phone=False, reduced_motion="no-preference"):
        options = dict(self.driver.devices["Pixel 7"]) if phone else {"viewport":{"width":1440, "height":900}}
        context = self.browser.new_context(**options, reduced_motion=reduced_motion)
        self.addCleanup(context.close)
        page = context.new_page()
        page.goto(EXAMPLE)
        return page

    def test_phone_delayed_failure_duplicate_tap_and_retry(self):
        page = self.open_example(phone=True)
        field = page.get_by_label("Request name")
        field.fill("Portable audio kit")
        button = page.get_by_role("button", name="Save changes")
        box = button.bounding_box()
        x, y = box["x"] + box["width"]/2, box["y"] + box["height"]/2
        page.touchscreen.tap(x, y)
        page.touchscreen.tap(x, y)
        status = page.get_by_role("status")
        expect(status).to_contain_text("Saving")
        expect(status).to_contain_text("Save failed")
        expect(field).to_have_value("Portable audio kit")
        page.get_by_role("link", name="History").tap()
        expect(page.get_by_text("Draft saved", exact=True)).to_have_count(0)
        page.get_by_role("link", name="Draft request").tap()
        button.tap()
        expect(status).to_contain_text("Changes saved")
        page.get_by_role("link", name="History").tap()
        expect(page.get_by_text("Draft saved", exact=True)).to_have_count(1)
        expect(page.get_by_text("Portable audio kit", exact=True)).to_be_visible()

    def test_keyboard_modal_cancel_restore_and_confirm(self):
        page = self.open_example()
        opener = page.get_by_role("button", name="Discard draft")
        opener.focus()
        opener.press("Enter")
        dialog = page.get_by_role("dialog", name="Discard this draft?")
        expect(dialog).to_be_visible()
        keep = dialog.get_by_role("button", name="Keep editing")
        expect(keep).to_be_focused()
        page.keyboard.press("Tab")
        expect(dialog.get_by_role("button", name="Discard draft")).to_be_focused()
        page.keyboard.press("Shift+Tab")
        expect(keep).to_be_focused()
        page.keyboard.press("Escape")
        expect(dialog).to_have_count(0)
        expect(opener).to_be_focused()
        opener.press("Enter")
        dialog.get_by_role("button", name="Discard draft").click()
        expect(page.get_by_role("heading", name="Draft discarded")).to_be_focused()

    def test_resize_navigation_and_back_preserve_edit(self):
        page = self.open_example()
        field = page.get_by_label("Request name")
        field.fill("Draft across breakpoints")
        for width, height in [(320,640), (412,839), (740,360), (768,900), (1440,900)]:
            page.set_viewport_size({"width":width, "height":height})
            expect(field).to_have_value("Draft across breakpoints")
            self.assertLessEqual(page.locator("html").evaluate("el=>el.scrollWidth"),width+1)
            expect(page.get_by_role("link", name="History")).to_be_visible()
        page.get_by_role("link", name="History").click()
        page.go_back()
        expect(field).to_have_value("Draft across breakpoints")
        expect(page.get_by_role("link", name="Draft request")).to_have_attribute("aria-current","page")

    def test_reduced_motion_and_validation(self):
        page = self.open_example(phone=True, reduced_motion="reduce")
        field = page.get_by_label("Request name")
        field.fill("  ")
        page.get_by_role("button", name="Save changes").tap()
        expect(field).to_be_focused()
        expect(field).to_have_attribute("aria-invalid", "true")
        expect(page.get_by_text("Enter a request name.")).to_be_visible()
        result = page.evaluate(INSPECT)
        self.assertTrue(result["reducedMotion"])
        self.assertEqual(result["findings"], [])
        self.assertEqual(page.evaluate("document.getAnimations().length"),0)

    def test_heading_reflow_at_double_text_size(self):
        page = self.open_example(phone=True)
        page.set_viewport_size({"width":320,"height":640})
        page.add_style_tag(content="html {font-size:200%}")
        expect(page.get_by_role("heading", name="Edit equipment request")).to_be_visible()
        self.assertLessEqual(page.locator("html").evaluate("el=>el.scrollWidth"),321)
        self.assertTrue(page.get_by_role("heading",name="Edit equipment request").evaluate(
            "el=>el.scrollWidth<=el.clientWidth+1"))

    def test_blocked_webfont_falls_back_without_hiding_the_task(self):
        page = self.open_example(phone=True)
        fixture = (ROOT / "assets/equipment-desk.html").read_text(encoding="utf-8")
        css = """<style>
          @font-face {font-family:DeskTest;src:url(/face.woff2);font-display:swap}
          :root {font-family:DeskTest,Roboto,system-ui,sans-serif}
        </style>"""
        page.route("https://desk.example.test/face.woff2", lambda route: route.abort())
        page.route("https://desk.example.test/", lambda route: route.fulfill(
            content_type="text/html", body=fixture.replace("</head>",css+"</head>")))
        page.goto("https://desk.example.test/")
        self.assertEqual(page.evaluate("""async () => {
          await document.fonts.ready;
          return [...document.fonts].find(f=>f.family==='DeskTest').status;
        }"""), "error")
        field = page.get_by_label("Request name")
        field.fill("Offline font check")
        expect(field).to_have_value("Offline font check")
        self.assertNotIn("document-overflow",[f["code"] for f in page.evaluate(INSPECT)["findings"]])
        expect(page.get_by_role("button", name="Save changes")).to_be_in_viewport()

    def test_text_contrast_on_three_product_surfaces(self):
        page = self.open_example()
        for selector, surface in [(".item", "#draft-view"), ("#save", "#save"), ("#history-link",".mast")]:
            with self.subTest(selector=selector):
                fg = page.locator(selector).evaluate("n=>getComputedStyle(n).color")
                bg = page.locator(surface).evaluate("n=>getComputedStyle(n).backgroundColor")
                low, high = sorted([luminance(fg), luminance(bg)])
                self.assertGreaterEqual((high+.05)/(low+.05),4.5)


if __name__ == "__main__":
    unittest.main()
