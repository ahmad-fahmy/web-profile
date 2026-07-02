"""Static site generator: renders template.html per bahasa + sitemap + robots.
Jalankan dari mana saja: python3 build/build.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import content

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = (ROOT / "build" / "template.html").read_text(encoding="utf-8")


def render_experience(items):
    blocks = []
    for it in items:
        stack = (f'\n  <p class="mt-3 text-sm text-muted">{it["stack"]}</p>'
                 if it["stack"] else "")
        blocks.append(f'''<article class="reveal relative ml-1 border-l border-line pl-8 pb-14 last:pb-0">
  <span class="absolute -left-[5px] top-1.5 h-2.5 w-2.5 rounded-full bg-accent"></span>
  <div class="flex flex-wrap items-baseline gap-x-3">
    <h3 class="font-display text-2xl font-semibold">{it["role"]}</h3>
    <span class="font-medium text-accent">{it["company"]}</span>
  </div>
  <p class="mt-1 text-sm text-muted"><time>{it["period"]}</time> · {it["location"]}</p>
  <p class="mt-3 max-w-2xl leading-relaxed">{it["desc"]}</p>{stack}
</article>''')
    return "\n".join(blocks)


def render_skill_groups(c):
    blocks = []
    for key, skills in content.SKILL_GROUPS:
        tags = "\n".join(
            f'    <li class="rounded-full border border-line px-4 py-1.5 text-sm transition-colors hover:border-accent hover:text-accent">{s}</li>'
            for s in skills)
        blocks.append(f'''<div class="reveal">
  <h3 class="text-sm font-semibold uppercase tracking-widest text-muted">{c["skill_group_titles"][key]}</h3>
  <ul class="mt-5 flex flex-wrap gap-2">
{tags}
  </ul>
</div>''')
    return "\n".join(blocks)


def render_education(items):
    blocks = []
    for it in items:
        blocks.append(f'''<div class="reveal card-lift rounded-2xl border border-line p-8">
  <h3 class="font-display text-xl font-semibold">{it["school"]}</h3>
  <p class="mt-2">{it["degree"]}</p>
  <p class="mt-1 text-sm text-muted"><time>{it["period"]}</time></p>
  <p class="mt-3 text-sm text-muted">{it["activities"]}</p>
</div>''')
    return "\n".join(blocks)


def render_jsonld(c):
    person = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": content.NAME,
        "jobTitle": "Fullstack Software Engineer",
        "description": c["description"],
        "worksFor": {"@type": "Organization", "name": "Eka Hospital"},
        "address": {"@type": "PostalAddress", "addressRegion": "Banten",
                    "addressCountry": "ID"},
        "alumniOf": [
            {"@type": "CollegeOrUniversity", "name": "Universitas Widyatama"},
            {"@type": "CollegeOrUniversity", "name": "Telkom PDC"},
        ],
        "email": f"mailto:{content.EMAIL}",
        "image": f"{content.SITE_URL}/assets/img/profile.jpg",
        "url": content.SITE_URL,
        "sameAs": [content.LINKEDIN_URL],
    }
    return json.dumps(person, ensure_ascii=False, indent=2)


def render_page(lang):
    c = content.CONTENT[lang]
    base = "../" if c["path"] else ""
    tokens = {
        "LANG": lang,
        "BASE": base,
        "SITE_URL": content.SITE_URL,
        "CANONICAL": f"{content.SITE_URL}/{c['path']}",
        "TITLE": c["title"],
        "DESCRIPTION": c["description"],
        "OG_LOCALE": c["og_locale"],
        "JSONLD": render_jsonld(c),
        "NAV_ABOUT": c["nav"]["about"],
        "NAV_EXPERIENCE": c["nav"]["experience"],
        "NAV_SKILLS": c["nav"]["skills"],
        "NAV_EDUCATION": c["nav"]["education"],
        "NAV_CONTACT": c["nav"]["contact"],
        "LANG_SWITCH_URL": c["lang_switch"]["url"],
        "LANG_SWITCH_LABEL": c["lang_switch"]["label"],
        "LANG_CURRENT": c["lang_switch"]["current"],
        "HERO_KICKER": c["hero"]["kicker"],
        "HERO_HEADLINE": c["hero"]["headline"],
        "HERO_META": c["hero"]["meta"],
        "HERO_CUE": c["hero"]["cue"],
        "ABOUT_LABEL": c["about"]["label"],
        "ABOUT_TEXT": c["about"]["text"],
        "PHOTO_ALT": c["about"]["photo_alt"],
        "EXPERIENCE_LABEL": c["experience_label"],
        "EXPERIENCE_ITEMS": render_experience(c["experience"]),
        "SKILLS_LABEL": c["skills_label"],
        "SKILL_GROUPS": render_skill_groups(c),
        "EDUCATION_LABEL": c["education_label"],
        "EDUCATION_CARDS": render_education(c["education"]),
        "TESTIMONIAL_LABEL": c["testimonial_label"],
        "QUOTE": c["quote"],
        "QUOTE_AUTHOR": c["quote_author"],
        "CONTACT_LABEL": c["contact"]["label"],
        "CONTACT_HEADING": c["contact"]["heading"],
        "CONTACT_TEXT": c["contact"]["text"],
        "CONTACT_EMAIL_LABEL": c["contact"]["email_label"],
        "CONTACT_LINKEDIN_LABEL": c["contact"]["linkedin_label"],
        "CONTACT_LOCATION": c["contact"]["location"],
        "EMAIL": content.EMAIL,
        "LINKEDIN_URL": content.LINKEDIN_URL,
    }
    html = TEMPLATE
    for key, value in tokens.items():
        html = html.replace("{{" + key + "}}", value)
    leftover = [t for t in html.split("{{")[1:]]
    assert not leftover, f"Token tak terganti di halaman {lang}: {leftover[0][:40]}"
    return html


def render_sitemap():
    urls = []
    for lang in ("id", "en"):
        c = content.CONTENT[lang]
        urls.append(f'''  <url>
    <loc>{content.SITE_URL}/{c["path"]}</loc>
    <xhtml:link rel="alternate" hreflang="id" href="{content.SITE_URL}/"/>
    <xhtml:link rel="alternate" hreflang="en" href="{content.SITE_URL}/en/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{content.SITE_URL}/"/>
  </url>''')
    body = "\n".join(urls)
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
{body}
</urlset>
'''


def render_robots():
    return f"User-agent: *\nAllow: /\n\nSitemap: {content.SITE_URL}/sitemap.xml\n"


def main():
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / "index.html").write_text(render_page("id"), encoding="utf-8")
    (ROOT / "en" / "index.html").write_text(render_page("en"), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(render_sitemap(), encoding="utf-8")
    (ROOT / "robots.txt").write_text(render_robots(), encoding="utf-8")
    print("Generated: index.html, en/index.html, sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
