"""Render the bottom-navigation CSS example and exercise its geometry."""

import os
import re
import unittest
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
GUIDE = (ROOT / "references/layout-navigation.md").read_text(encoding="utf-8")
SHELL_CSS = re.search(r"```css\n(.+?)\n```", GUIDE, re.S).group(1)
MARKUP = """
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  * { box-sizing: border-box }
  body { margin: 0; font: 1rem/1.5 sans-serif }
  main { padding: 1rem }
  ul { min-height: 150vh }
  .bottom-nav { display:flex; flex-wrap:wrap; gap:.25rem }
  .bottom-nav a { display:grid; align-content:center; padding:0 .5rem; max-width:100% }
  #save { min-height:3rem; padding:.25rem 1rem; font:inherit }
  CSS_EXAMPLE
</style>
<div class="shell"><header>Request</header>
<main><ul><li>Unprocessed requests</li></ul><button id="save">Save request</button></main>
<nav class="bottom-nav"><a href="#requests">Requests</a><a href="#inventory">Equipment inventory</a>
<a href="#activity">Activity history</a></nav></div>
""".replace("CSS_EXAMPLE", SHELL_CSS)


class AdaptiveShellTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.driver = sync_playwright().start()
        cls.browser = cls.driver.chromium.launch(executable_path=os.getenv("BROWSER_EXECUTABLE"))

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.driver.stop()

    def check_layout(self, width, height, text_size, touch):
        context = self.browser.new_context(viewport={"width":width,"height":height},
                                           is_mobile=touch, has_touch=touch)
        try:
            page = context.new_page()
            page.set_content(MARKUP)
            page.add_style_tag(content=f"html {{ font-size:{text_size}% }}")
            button = page.get_by_role("button", name="Save request")
            button.focus()
            button.scroll_into_view_if_needed()
            self.assertTrue(button.evaluate("""el => {
              const r = el.getBoundingClientRect();
              return el.contains(document.elementFromPoint(r.x+r.width/2, r.y+r.height/2));
            }"""))
            self.assertLessEqual(page.locator("html").evaluate("el => el.scrollWidth"), width + 1)
            nav_box = page.locator("nav").bounding_box()
            self.assertLessEqual(nav_box["y"] + nav_box["height"], height + 1)
            button.evaluate("el => el.onclick = () => el.dataset.activated = 'yes'")
            if touch:
                button.tap()
            else:
                button.press("Enter")
            self.assertEqual(button.get_attribute("data-activated"), "yes")
        finally:
            context.close()

    def test_phone_reflow(self):
        self.check_layout(320, 640, 100, True)

    def test_phone_double_text(self):
        self.check_layout(360, 800, 200, True)

    def test_android_portrait(self):
        self.check_layout(412, 839, 100, True)

    def test_short_landscape(self):
        self.check_layout(740, 360, 200, True)

    def test_intermediate(self):
        self.check_layout(768, 900, 100, False)

    def test_desktop_keyboard(self):
        self.check_layout(1440, 900, 100, False)


if __name__ == "__main__":
    unittest.main()
