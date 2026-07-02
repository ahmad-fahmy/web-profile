import json
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

ROOT = Path(__file__).resolve().parent.parent


class TestBuild(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import build as builder
        builder.main()
        cls.id_html = (ROOT / "index.html").read_text(encoding="utf-8")
        cls.en_html = (ROOT / "en" / "index.html").read_text(encoding="utf-8")
        cls.sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        cls.robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        import content
        cls.site = content.SITE_URL

    def test_outputs_exist_and_no_leftover_tokens(self):
        for html in (self.id_html, self.en_html):
            self.assertNotIn("{{", html)

    def test_lang_attributes(self):
        self.assertIn('<html lang="id"', self.id_html)
        self.assertIn('<html lang="en"', self.en_html)

    def test_canonical_urls(self):
        self.assertIn(f'<link rel="canonical" href="{self.site}/">', self.id_html)
        self.assertIn(f'<link rel="canonical" href="{self.site}/en/">', self.en_html)

    def test_hreflang_alternates_on_both_pages(self):
        for html in (self.id_html, self.en_html):
            self.assertIn(f'hreflang="id" href="{self.site}/"', html)
            self.assertIn(f'hreflang="en" href="{self.site}/en/"', html)
            self.assertIn('hreflang="x-default"', html)

    def test_jsonld_person(self):
        for html in (self.id_html, self.en_html):
            m = re.search(
                r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
            self.assertIsNotNone(m)
            data = json.loads(m.group(1))
            self.assertEqual(data["@type"], "Person")
            self.assertEqual(data["name"], "Ahmad Fahmy")
            self.assertEqual(data["worksFor"]["name"], "Eka Hospital")
            self.assertIn("linkedin.com/in/ahmadfahmy", data["sameAs"][0])

    def test_years_of_experience_rendered_dynamically(self):
        import content
        self.assertGreaterEqual(content.years_of_experience(), 12)
        for html in (self.id_html, self.en_html):
            self.assertIn(content.YEARS_EXP, html)

    def test_content_differs_per_language(self):
        self.assertIn("Pengalaman", self.id_html)
        self.assertNotIn("Pengalaman", self.en_html)
        self.assertIn("Dec 2021 – Present", self.en_html)

    def test_all_five_experience_entries(self):
        for html in (self.id_html, self.en_html):
            for company in ("Eka Hospital", "Bhinneka.Com", "UangTeman.com",
                            "Carijasa.co.id", "dr.bizz"):
                self.assertIn(company, html)

    def test_requested_stack_keywords_present(self):
        for kw in ("Typesense", "ClickHouse", "TanStack", "Laravel", "Turborepo"):
            self.assertIn(kw, self.id_html)

    def test_asset_paths_relative_per_page(self):
        self.assertIn('href="assets/style.css"', self.id_html)
        self.assertIn('href="../assets/style.css"', self.en_html)
        self.assertIn('src="../assets/img/profile.jpg"', self.en_html)

    def test_single_h1(self):
        for html in (self.id_html, self.en_html):
            self.assertEqual(html.count("<h1"), 1)

    def test_og_and_twitter_meta(self):
        for html in (self.id_html, self.en_html):
            self.assertIn('property="og:image"', html)
            self.assertIn(f'{self.site}/assets/og-image.png', html)
            self.assertIn('name="twitter:card"', html)

    def test_importmap_pins_three(self):
        self.assertIn("three@0.170.0", self.id_html)

    def test_sitemap_and_robots(self):
        self.assertIn(f"<loc>{self.site}/</loc>", self.sitemap)
        self.assertIn(f"<loc>{self.site}/en/</loc>", self.sitemap)
        self.assertIn('hreflang="id"', self.sitemap)
        self.assertIn(f"Sitemap: {self.site}/sitemap.xml", self.robots)

    def test_esc_helper_escapes_html(self):
        import build as builder
        self.assertEqual(builder.esc('a"&<b>'), "a&quot;&amp;&lt;b&gt;")

    def test_jsonld_has_no_script_breakout(self):
        for html in (self.id_html, self.en_html):
            m = re.search(
                r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
            self.assertNotIn("</", m.group(1))


if __name__ == "__main__":
    unittest.main()
