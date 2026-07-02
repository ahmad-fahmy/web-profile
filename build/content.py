"""Konten bilingual + konfigurasi situs.
Satu-satunya file yang perlu diedit untuk mengubah isi website.
Setelah edit: jalankan ./build.sh
"""

from datetime import date

SITE_URL = "https://ahmadfah.my"  # domain final — ganti sekali di sini jika berubah
LINKEDIN_URL = "https://www.linkedin.com/in/ahmadfahmy"
EMAIL = "madfahmy@gmail.com"
NAME = "Ahmad Fahmy"

CAREER_START = date(2014, 2, 1)  # awal timeline pengalaman: Web Developer di dr.bizz


def years_of_experience(start=CAREER_START):
    today = date.today()
    return today.year - start.year - ((today.month, today.day) < (start.month, start.day))


YEARS_EXP = f"{years_of_experience()}+"  # dihitung ulang setiap ./build.sh

SKILL_GROUPS = [
    ("langs", ["TypeScript", "JavaScript", "PHP (Laravel, Phalcon)", "Vue 3 / Nuxt", "ReactJS"]),
    ("frontend", ["Tailwind CSS", "TanStack Query & Table", "shadcn-vue / Radix", "VueUse", "vee-validate + Zod"]),
    ("data", ["Typesense", "ClickHouse", "Redis"]),
    ("tooling", ["Turborepo", "Vitest", "Playwright", "Sentry", "Git", "System Architecture", "HIS Integration (TrakCare)"]),
]

_EKA_STACK = "PHP (Laravel) · Nuxt (Vue 3) · TypeScript · TanStack · Tailwind CSS · Turborepo · Typesense · ClickHouse · Vitest · Playwright"
_QUOTE = "We work on several website projects and the result is very satisfyingly good. Gonna do some more for sure."

CONTENT = {
    "id": {
        "path": "",
        "og_locale": "id_ID",
        "title": "Ahmad Fahmy — Fullstack Software Engineer | Indonesia",
        "description": f"Ahmad Fahmy adalah Fullstack Software Engineer di Eka Hospital, Banten, Indonesia. {YEARS_EXP} tahun membangun produk digital untuk kesehatan dan e-commerce dengan Laravel, Vue/Nuxt, dan TypeScript.",
        "nav": {"about": "Tentang", "experience": "Pengalaman", "skills": "Keahlian",
                "education": "Pendidikan", "contact": "Kontak"},
        "lang_switch": {"url": "en/", "label": "EN", "current": "ID"},
        "hero": {
            "kicker": "Fullstack Software Engineer",
            "headline": "Membangun perangkat lunak yang jujur, rapi, dan bisa diandalkan.",
            "meta": "Eka Hospital · Banten, Indonesia",
            "cue": "Gulir",
        },
        "about": {
            "label": "Tentang",
            "text": f"Software engineer dengan {YEARS_EXP} tahun pengalaman membangun produk digital di industri kesehatan dan retail — dari marketplace hingga sistem rumah sakit. Lulusan Sistem Informasi Universitas Widyatama, terbiasa bekerja lintas tim dan menjaga kualitas dari arsitektur hingga baris kode terakhir.",
            "photo_alt": "Foto Ahmad Fahmy",
        },
        "experience_label": "Pengalaman",
        "experience": [
            {"role": "Fullstack Software Engineer", "company": "Eka Hospital",
             "period": "Des 2021 – Sekarang", "location": "Indonesia",
             "desc": "Berkolaborasi dengan tim product, quality assurance, dan engineering untuk mengintegrasikan sistem HIS (TrakCare) melalui pendekatan digitalisasi yang meningkatkan pengalaman pasien sebelum, selama, dan setelah berada di rumah sakit. Merancang arsitektur core system, mengembangkan, dan memelihara sistem.",
             "stack": _EKA_STACK},
            {"role": "Software Engineer", "company": "Bhinneka.Com",
             "period": "Jul 2017 – Des 2021", "location": "Jakarta Raya, Indonesia",
             "desc": "Berkolaborasi dengan tim data scientist, product, dan R&D untuk menulis ulang website; mengembangkan customer-facing website, CMS, dan sales center untuk sistem marketplace.",
             "stack": "PHP (Phalcon) · jQuery · Redis · ReactJS · Lerna"},
            {"role": "Software Engineer", "company": "UangTeman.com",
             "period": "Jul 2016 – Jun 2017", "location": "Jakarta Raya, Indonesia",
             "desc": "Berkolaborasi dengan data scientist, tim product, dan desainer UI/UX lintas disiplin untuk menghadirkan inovasi yang dipakai perusahaan.",
             "stack": ""},
            {"role": "Frontend Developer", "company": "Carijasa.co.id",
             "period": "Agu 2015 – Jul 2016", "location": "Jakarta Raya, Indonesia",
             "desc": "Membangun dan memelihara website marketplace penyedia jasa di Indonesia; mengerjakan frontend dari desain UI/UX, template email HTML, dan website responsif.",
             "stack": ""},
            {"role": "Web Developer", "company": "dr.bizz",
             "period": "Feb 2014 – Agu 2015", "location": "Tangerang, Indonesia",
             "desc": "Mengembangkan website perusahaan; proyek utama Ideact!, brainstorming tool berbasis Zend Framework 2 dengan konsep media sosial dan gamifikasi.",
             "stack": ""},
        ],
        "skills_label": "Keahlian",
        "skill_group_titles": {"langs": "Bahasa & Framework", "frontend": "Frontend & UI",
                               "data": "Data & Search", "tooling": "Tooling & Praktik"},
        "education_label": "Pendidikan",
        "education": [
            {"school": "Universitas Widyatama", "degree": "S1 Sistem Informasi · IPK 3.52",
             "period": "2010 – 2013", "activities": "Senat Mahasiswa · HIMASI"},
            {"school": "Telkom PDC", "degree": "Diploma Web Developer · IPK 3.23",
             "period": "2008 – 2010", "activities": "Trainee Assistant"},
        ],
        "testimonial_label": "Rekomendasi",
        "quote": _QUOTE,
        "quote_author": "Ageng Raditya",
        "contact": {
            "label": "Kontak",
            "heading": "Mari terhubung.",
            "text": "Terbuka untuk diskusi proyek, kolaborasi, atau sekadar bertukar pikiran seputar rekayasa perangkat lunak.",
            "email_label": "Kirim email",
            "linkedin_label": "LinkedIn",
            "location": "Banten, Indonesia",
        },
    },
    "en": {
        "path": "en/",
        "og_locale": "en_US",
        "title": "Ahmad Fahmy — Fullstack Software Engineer | Indonesia",
        "description": f"Ahmad Fahmy is a Fullstack Software Engineer at Eka Hospital, Indonesia, with {YEARS_EXP} years of experience building digital products for healthcare and e-commerce using Laravel, Vue/Nuxt, and TypeScript.",
        "nav": {"about": "About", "experience": "Experience", "skills": "Skills",
                "education": "Education", "contact": "Contact"},
        "lang_switch": {"url": "", "label": "ID", "current": "EN"},
        "hero": {
            "kicker": "Fullstack Software Engineer",
            "headline": "Building honest, well-crafted, dependable software.",
            "meta": "Eka Hospital · Banten, Indonesia",
            "cue": "Scroll",
        },
        "about": {
            "label": "About",
            "text": f"A software engineer with {YEARS_EXP} years of experience building digital products in healthcare and retail — from marketplaces to hospital systems. An Information System graduate of Universitas Widyatama, comfortable working across teams and caring for quality from architecture down to the last line of code.",
            "photo_alt": "Portrait of Ahmad Fahmy",
        },
        "experience_label": "Experience",
        "experience": [
            {"role": "Fullstack Software Engineer", "company": "Eka Hospital",
             "period": "Dec 2021 – Present", "location": "Indonesia",
             "desc": "Collaborating with product, quality assurance, and engineering teams to integrate the HIS (TrakCare) through a digitalization approach that improves the patient experience before, during, and after their hospital visit. Designing the core system architecture, developing, and maintaining the systems.",
             "stack": _EKA_STACK},
            {"role": "Software Engineer", "company": "Bhinneka.Com",
             "period": "Jul 2017 – Dec 2021", "location": "Greater Jakarta Area, Indonesia",
             "desc": "Collaborated with data science, product, and R&D teams to rewrite the website; developed the customer-facing website, content management system, and sales center for the marketplace platform.",
             "stack": "PHP (Phalcon) · jQuery · Redis · ReactJS · Lerna"},
            {"role": "Software Engineer", "company": "UangTeman.com",
             "period": "Jul 2016 – Jun 2017", "location": "Greater Jakarta Area, Indonesia",
             "desc": "Collaborated with data scientists, product teams, and UI/UX designers across disciplines to ship innovations used by the company.",
             "stack": ""},
            {"role": "Frontend Developer", "company": "Carijasa.co.id",
             "period": "Aug 2015 – Jul 2016", "location": "Greater Jakarta Area, Indonesia",
             "desc": "Built and maintained a marketplace website for service providers in Indonesia; implemented frontends from UI/UX designs, HTML email templates, and responsive layouts.",
             "stack": ""},
            {"role": "Web Developer", "company": "dr.bizz",
             "period": "Feb 2014 – Aug 2015", "location": "Tangerang, Indonesia",
             "desc": "Developed the company website; the main project, Ideact!, was a brainstorming tool built on Zend Framework 2 using social media and gamification concepts.",
             "stack": ""},
        ],
        "skills_label": "Skills",
        "skill_group_titles": {"langs": "Languages & Frameworks", "frontend": "Frontend & UI",
                               "data": "Data & Search", "tooling": "Tooling & Practices"},
        "education_label": "Education",
        "education": [
            {"school": "Universitas Widyatama", "degree": "Bachelor's Degree in Information System · GPA 3.52",
             "period": "2010 – 2013", "activities": "University Student Senate · HIMASI"},
            {"school": "Telkom PDC", "degree": "Diploma in Web Development · GPA 3.23",
             "period": "2008 – 2010", "activities": "Trainee Assistant"},
        ],
        "testimonial_label": "Recommendation",
        "quote": _QUOTE,
        "quote_author": "Ageng Raditya",
        "contact": {
            "label": "Contact",
            "heading": "Let's connect.",
            "text": "Open to project discussions, collaboration, or simply trading notes on software engineering.",
            "email_label": "Send an email",
            "linkedin_label": "LinkedIn",
            "location": "Banten, Indonesia",
        },
    },
}
