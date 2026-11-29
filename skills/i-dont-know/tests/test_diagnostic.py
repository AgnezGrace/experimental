"""Run with Python, Playwright and Chromium. Optionally set BROWSER_EXECUTABLE."""

import os
import unittest
from pathlib import Path

from playwright.sync_api import sync_playwright


SKILL = Path(__file__).resolve().parents[1]
INSPECT = (SKILL / "scripts/inspect-ui.js").read_text(encoding="utf-8")


class DiagnosticTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.driver = sync_playwright().start()
        cls.browser = cls.driver.chromium.launch(executable_path=os.getenv("BROWSER_EXECUTABLE"))

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.driver.stop()

    def setUp(self):
        self.context = self.browser.new_context(
            viewport={"width": 360, "height": 800}, is_mobile=True, has_touch=True
        )
        self.addCleanup(self.context.close)
        self.page = self.context.new_page()

    def render(self, html):
        self.page.set_content('<meta name="viewport" content="width=device-width, initial-scale=1">' + html)

    def codes(self):
        return [row["code"] for row in self.page.evaluate(INSPECT)["findings"]]

    def test_document_spills(self):
        self.render('<div style="width:600px">Wide</div>')
        self.assertIn("document-overflow", self.codes())

    def test_wide_table_scrolls_locally(self):
        self.render('<section style="overflow:auto"><table style="width:600px"><tr><td>A</td></tr></table></section>')
        self.assertNotIn("document-overflow", self.codes())

    def test_touch_viewport_missing(self):
        self.page.set_content('<button>Edit</button>')
        self.assertIn("check-mobile-viewport", self.codes())

    def test_small_emoji_command_and_unnamed_button(self):
        self.render('<button style="width:18px;height:18px;padding:0">📦</button><button id="blank"></button>')
        self.assertTrue({"review-target", "review-emoji-control", "inspect-control-name"}.issubset(self.codes()))

    def test_named_svg_and_reaction_as_content(self):
        self.render('<button aria-label="Archive" style="width:48px;height:48px"><svg aria-hidden="true"></svg></button><p>A visitor wrote 🎉</p>')
        self.assertEqual([], self.codes())

    def test_placeholder_only_and_external_label(self):
        self.render('<input id="q" placeholder="Name"><label for="m">Member</label><input id="m" placeholder="ID">')
        rows = [f for f in self.page.evaluate(INSPECT)["findings"] if f["code"] == "review-visible-field-label"]
        self.assertEqual([r["element"] for r in rows], ["input#q"])

    def test_dialog_name_and_focus_occlusion(self):
        self.render('<button id="edit" style="width:64px;height:48px">Edit</button><div style="position:fixed;inset:0;background:white"></div><section role="dialog">Really?</section>')
        self.page.locator("#edit").focus()
        self.assertTrue({"inspect-dialog-name", "review-focus-occlusion"}.issubset(self.codes()))

    def test_closed_ui_is_ignored(self):
        self.render('<dialog><button>📦</button></dialog><section hidden><input placeholder="Name"></section>')
        self.assertEqual(self.codes(), [])

    def test_reduced_motion_is_reported_without_changing_the_page(self):
        self.render('<button style="width:64px;height:48px">Edit</button>')
        self.page.emulate_media(reduced_motion="reduce")
        html = self.page.content()
        self.assertTrue(self.page.evaluate(INSPECT)["reducedMotion"])
        self.assertEqual(html, self.page.content())


if __name__ == "__main__":
    unittest.main()
