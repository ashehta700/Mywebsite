#!/usr/bin/env python3
"""Builds the static pages of ahmedshehta.online.

Edit the content below, then run from the repository root:

    python3 tools/build_site.py

It writes index.html, ar/, services/, projects/, about/, press/, 404.html and
sitemap.xml. Shared styles and scripts live in assets/site.css and assets/site.js.
"""
import html
import hashlib
import json
import os

SITE = "https://ahmedshehta.online"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Cache-busting version for the shared CSS/JS, so long browser caching is safe
ASSET_V = hashlib.sha1(b"".join(open(os.path.join(ROOT, "assets", n), "rb").read() for n in ("site.css", "site.js"))).hexdigest()[:8]
TODAY = "2026-12-17"
GA = "G-K41C5BSM65"
WHATSAPP = "https://wa.me/201286047384"
LINKEDIN = "https://www.linkedin.com/in/ahmed-shehta"
GITHUB = "https://github.com/ashehta700"
FACEBOOK = "https://www.facebook.com/Shehta007"
UPWORK = "https://www.upwork.com/freelancers/~01230bfdc8817e983d"
WIKIDATA = "https://www.wikidata.org/wiki/Q142403529"
CV = "/images/ahmed-shehta-cv.pdf"
PHOTO = "/images/ahmed-shehta.jpg"
OG = "/images/og-image.jpg"

e = html.escape

PERSON_ID = SITE + "/#person"
PERSON = {
    "@type": "Person",
    "@id": PERSON_ID,
    "name": "Ahmed Shehta",
    "givenName": "Ahmed",
    "familyName": "Shehta",
    "alternateName": ["أحمد شحته", "أحمد شحتة", "احمد شحته"],
    "description": "AI Engineer and PMP-certified Technical Project Lead in Jeddah, Saudi Arabia. Builds agentic systems, Document AI, private LLM assistants and GeoAI for holding groups, enterprises and national-scale government projects. 4+ years building AI and 10+ years delivering national projects in Egypt and Saudi Arabia.",
    "jobTitle": ["AI Engineer", "Technical Project Lead"],
    "worksFor": {"@type": "Organization", "name": "GeoMakani"},
    "address": {"@type": "PostalAddress", "addressLocality": "Jeddah", "addressCountry": "SA"},
    "nationality": {"@type": "Country", "name": "Egypt"},
    "alumniOf": {"@type": "CollegeOrUniversity", "name": "Faculty of Computers and Information, Zagazig University", "alternateName": "كلية الحاسبات والمعلومات - جامعة الزقازيق"},
    "hasCredential": [
        {"@type": "EducationalOccupationalCredential", "name": "Project Management Professional (PMP)", "credentialCategory": "certification", "recognizedBy": {"@type": "Organization", "name": "Project Management Institute (PMI)"}},
        {"@type": "EducationalOccupationalCredential", "name": "Oracle Cloud Infrastructure Associate", "credentialCategory": "certification", "recognizedBy": {"@type": "Organization", "name": "Oracle"}},
        {"@type": "EducationalOccupationalCredential", "name": "Machine Learning & AI diploma", "credentialCategory": "diploma", "recognizedBy": {"@type": "Organization", "name": "AMIT"}},
    ],
    "knowsAbout": ["Artificial Intelligence", "AI Agents", "Agentic AI", "Enterprise Resource Planning (ERP)", "Large Language Models (LLMs)", "Retrieval-Augmented Generation (RAG)", "Document AI", "OCR", "Speech Recognition (ASR) and Text-to-Speech", "Computer Vision", "YOLOv8", "GeoAI", "Geographic Information Systems (GIS)", "Vector Databases", "Project Management", "Agile and Scrum", "Python", "FastAPI", "Django", "Docker", "Kubernetes", "Digital Transformation"],
    "knowsLanguage": ["Arabic", "English"],
    "url": SITE + "/",
    "image": {"@type": "ImageObject", "url": SITE + PHOTO, "width": 800, "height": 800, "caption": "Ahmed Shehta (أحمد شحته)"},
    "subjectOf": [
        {"@type": "NewsArticle", "url": "https://www.elwatannews.com/news/details/6499316", "publisher": {"@type": "Organization", "name": "El Watan News"}, "datePublished": "2023-03-30", "inLanguage": "ar"},
        {"@type": "NewsArticle", "url": "https://www.dostor.org/4344845", "publisher": {"@type": "Organization", "name": "Al-Dostor"}, "inLanguage": "ar"},
        {"@type": "NewsArticle", "url": "https://akhbarelyom.com/news/newdetails/4044924/1/", "publisher": {"@type": "Organization", "name": "Akhbar El-Yom"}, "inLanguage": "ar"},
        {"@type": "NewsArticle", "url": "https://gate.ahram.org.eg/daily/NewsPrint/892553.aspx", "publisher": {"@type": "Organization", "name": "Al-Ahram"}, "datePublished": "2023-03-22", "inLanguage": "ar"},
    ],
    "sameAs": [LINKEDIN, GITHUB, FACEBOOK, UPWORK, WIKIDATA],
}
WEBSITE = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Ahmed Shehta", "inLanguage": ["en", "ar"], "publisher": {"@id": PERSON_ID}}

# ---------------------------------------------------------------- content
CASES = [
    {
        "slug": "agentic-erp", "vis": "erp", "big": True,
        "title": "Agentic ERP for a holding group",
        "short": "AI agents woven through a holding company's ERP, serving everyone from the board of directors to every employee across its subsidiaries.",
        "tags": ["AI agents", "LLM orchestration", "ERP", "In progress"],
        "answer": "Ahmed Shehta is building an agentic ERP for a holding group: AI agents that sit inside the company's ERP and support everyone from the board of directors to each employee across its subsidiaries.",
        "body": [
            ("The idea", "Most ERP systems record work after people do it. An agentic ERP adds AI agents that do part of the work: they prepare reports, route and pre-check approvals, answer questions about the company's own data and follow up on tasks, while people stay in control of every decision that matters."),
            ("Who it serves", "The system covers the whole group: the board and executives get summaries and decision support, department heads in finance, operations and people get agents that handle routine requests, and every employee can ask for what they need in plain language."),
            ("Ahmed's role", "Ahmed leads the design and delivery: the agent architecture, how agents connect to ERP data and permissions, and the rollout plan across the group's companies."),
        ],
        "facts": [("Status", "In progress"), ("Scope", "Board to every employee"), ("Focus", "AI agents in ERP"), ("Role", "AI lead")],
        "shot": None,
    },
    {
        "slug": "smart-archive-system", "vis": "doc",
        "title": "Smart Archive System",
        "short": "OCR + LLMs + vector search that lets staff search large paper archives in plain language.",
        "tags": ["OCR", "LLMs", "Semantic search", "FastAPI"],
        "answer": "The Smart Archive System, built by Ahmed Shehta, turns scanned paper archives into a searchable knowledge base: OCR reads the documents, embeddings index them, and staff search or chat with the archive in plain language.",
        "body": [
            ("The problem", "Government bodies and companies keep decades of paper records. Finding one document means knowing where it was filed, and the content itself cannot be searched."),
            ("What was built", "A pipeline that scans and OCRs documents, stores the text with compression, indexes it with sentence-transformer embeddings and full-text search, and lets users ask questions in natural language through an LLM chat on top of the archive."),
            ("Ahmed's role", "Technical lead: architecture, the OCR and retrieval pipeline, the FastAPI services and on-premise deployment with Docker."),
        ],
        "facts": [("Stack", "pytesseract, sentence-transformers, FAISS, FastAPI"), ("Search", "Full-text + semantic"), ("LLM", "GPT / GPT4All"), ("Deployment", "On-premise")],
        "shot": ("smart-archive-system", "Smart Archive System interface"),
    },
    {
        "slug": "offline-enterprise-rag-chatbot", "vis": "chat",
        "title": "Offline Enterprise RAG Chatbot",
        "short": "A fully offline assistant over an organisation's own knowledge, with Weaviate and local LLMs.",
        "tags": ["RAG", "Weaviate", "Local LLMs"],
        "answer": "Ahmed Shehta built a fully offline enterprise RAG chatbot that answers questions from an organisation's own content using a Weaviate vector database and local LLMs, so no data leaves the premises.",
        "body": [
            ("The problem", "Many public bodies cannot send internal documents to cloud AI services, yet staff and the public need fast, accurate answers from that content."),
            ("What was built", "A retrieval-augmented generation assistant: content is collected by web scraping, chunked and stored in Weaviate, and answered by LLMs that run locally on the organisation's own servers."),
            ("Ahmed's role", "Designed the retrieval pipeline, chose and tuned the local models and delivered the system on-premise."),
        ],
        "facts": [("Approach", "Retrieval-augmented generation"), ("Vector DB", "Weaviate"), ("Models", "Local LLMs"), ("Data", "Never leaves the premises")],
        "shot": None,
    },
    {
        "slug": "drive-thru-ai-agent", "vis": "voice",
        "title": "Drive-Thru AI Agent",
        "short": "End-to-end voice ordering: speech recognition, text-to-speech and LLM orchestration integrated with POS.",
        "tags": ["ASR", "TTS", "LLM agents", "POS"],
        "answer": "Ahmed Shehta built a drive-thru voice agent that takes orders by voice end to end, combining speech recognition, text-to-speech and an LLM that places the order in the point-of-sale system.",
        "body": [
            ("The problem", "Drive-thru lanes depend on staff taking orders quickly and correctly at peak times."),
            ("What was built", "A voice agent that listens to the customer, understands the order with an LLM, confirms it with natural speech and sends it straight to the POS system."),
            ("Ahmed's role", "Designed the agent flow and integrated ASR, TTS, the LLM and the POS system."),
        ],
        "facts": [("Speech", "ASR + TTS"), ("Brain", "LLM orchestration"), ("Integration", "Point of sale"), ("Type", "Voice AI agent")],
        "shot": None,
    },
    {
        "slug": "ai-building-detection", "vis": "geo",
        "title": "AI Building Detection",
        "short": "YOLOv8 pipeline that extracts buildings from aerial and satellite imagery straight into GIS.",
        "tags": ["YOLOv8", "GeoAI", "GIS"],
        "answer": "Ahmed Shehta's AI Building Detection pipeline uses YOLOv8 to find buildings and urban features in aerial and satellite imagery and loads the results straight into GIS layers.",
        "body": [
            ("The problem", "Mapping buildings and spotting new construction by hand across large areas is slow and expensive."),
            ("What was built", "A computer vision pipeline that detects buildings in imagery with YOLOv8, converts detections to map coordinates and publishes them as GIS layers for planners."),
            ("Ahmed's role", "Built the detection pipeline and its GIS integration, part of his wider GeoAI work and Master's research."),
        ],
        "facts": [("Model", "YOLOv8"), ("Input", "Aerial & satellite imagery"), ("Output", "GIS layers"), ("Field", "GeoAI")],
        "shot": None,
    },
    {
        "slug": "nsdi-geo-portal", "vis": "map",
        "title": "NSDI Geo Portal, Egypt",
        "short": "National Spatial Data Infrastructure portal for secure sharing of geospatial data across government.",
        "tags": ["National scale", "Django", "OGC services"],
        "answer": "Ahmed Shehta was project manager and Scrum Master for Egypt's National Spatial Data Infrastructure (NSDI) portal, which lets government bodies securely manage and share geospatial data.",
        "body": [
            ("The project", "Egypt's National Spatial Data Infrastructure connects government entities around shared, standard geospatial data for planning and monitoring urban change."),
            ("What was built", "An enterprise web portal with authentication, role-based access and integrated GIS, publishing WMS, WMTS and WFS services through OpenLayers and a custom Django backend."),
            ("Ahmed's role", "Project manager and Scrum Master: coordinated government entities, consultants and the software team, ran the sprints and delivered the portal and its handover. The project was covered by Egyptian national press in 2023."),
        ],
        "facts": [("Scale", "National"), ("Years", "2022 to 2023"), ("Stack", "Django, OpenLayers, OGC"), ("Role", "PM & Scrum Master")],
        "shot": ("nsdi-geo-portal", "NSDI Geo Portal"),
    },
]

OTHER = [
    ("AI Teacher-Student Platform", "Adaptive learning web app with LLM-powered assessments, used by Menoufia University students.", "ai", "Django · LLM", "https://www.youtube.com/watch?v=F41Q0TRTpTU"),
    ("Street Object Detection & GeoMapping", "Detects buildings, doors and windows in street panoramas and maps them to real coordinates.", "ai geo", "Deep learning · GeoPandas", "https://www.youtube.com/watch?v=xlk15hcf8Oo"),
    ("GhostShield v2.3 Pro", "Free screen-share privacy tool that hides private windows on Zoom, Meet and Teams.", "tool", "C# · Chrome extension", "/ghostshield/"),
    ("GIS Data Downloader v5.0", "Pick an area and download clean GIS data from open sources in professional formats.", "geo tool", "Python · Streamlit", "https://www.youtube.com/watch?v=vjLw6d8sPtA"),
    ("Daily Tasks Survey Application", "Task and progress tracking for surveying teams with live GPS and maps.", "geo", "Django · PostgreSQL", None),
    ("PostgreSQL Auto Backup Tool", "Windows app that schedules and automates PostgreSQL backups and restores.", "tool", "Python · Tkinter", None),
    ("FastAPI Backend Platform", "Production FastAPI service with Docker and GitHub Actions pipelines.", "tool", "FastAPI · Docker", None),
]

SERVICES = [
    ("flow", "Agentic systems & AI-powered ERP", "AI agents that run approvals, reporting and daily operations across a company, with people in the loop.", ["Agent design on top of your ERP and data", "Permissions and audit trails for every agent action", "Rollout from one department to the whole group"]),
    ("doc", "Document AI & smart archiving", "Arabic and English OCR with natural-language search over legacy archives.", ["Scanning and OCR pipelines", "Semantic and full-text search", "Chat with your archive"]),
    ("chat", "Private enterprise assistants (RAG)", "Chatbots on your own data, offline when policy demands it.", ["On-premise or private cloud", "Local or hosted LLMs", "Answers that cite your own documents"]),
    ("mic", "Voice AI agents", "Speech recognition, text-to-speech and LLMs wired into real systems.", ["Arabic and English voice", "Integration with POS, CRM or call flows", "Human hand-off"]),
    ("map", "GeoAI", "Buildings, encroachments and urban features from aerial and satellite imagery.", ["Object detection on imagery", "Change detection", "Results as GIS layers"]),
    ("flag", "AI project delivery (PMP)", "PMP-led delivery from scope to handover, for government and enterprise.", ["Scope, plan and risk", "Vendor and stakeholder coordination", "Agile delivery and handover"]),
    ("cap", "Workshops & training", "Hands-on sessions on AI agents, LLMs, RAG and running AI projects.", ["For leadership or technical teams", "Arabic or English", "Built around your use cases"]),
]

XP = [
    ("04/2025 – Present", "Technical Project Lead | Senior Software Engineer", "GeoMakani · Jeddah, Saudi Arabia", ["Built a smart archiving system using OCR, LLMs and large-scale data compression.", "Designed and optimised modular APIs (Django, FastAPI, Flask).", "Built a geoportal and website with advanced GIS features.", "Deployed on-premise with Docker, Kubernetes and CI/CD."]),
    ("01/2025 – 03/2025", "Project Manager", "Alqotr Company · Riyadh, Saudi Arabia", ["Directed digital transformation and GIS-based national projects.", "Ensured compliance with Saudi government standards.", "Led large teams for digitisation and field data collection."]),
    ("01/2024 – 12/2024", "Projects Manager", "EDGE-Pro Company · New Cairo, Egypt", ["Oversaw four national projects across Egypt and Saudi Arabia (e-government, GIS).", "Led the project manager group in Egypt and coordinated remote teams in Saudi Arabia."]),
    ("01/2022 – 12/2023", "Project Manager & Scrum Master", "EDGE-Pro Company · Cairo, Egypt", ["Delivered Egypt's National Spatial Data Infrastructure (NSDI) portal.", "Coordinated government entities, consultants and technical teams.", "Ran Agile sprints and backlogs for the software team."]),
    ("01/2022 – 12/2023", "IT Manager & Full-Stack Developer", "NSDI Project · EDGE-Pro Company, Cairo", ["Headed IT operations for the NSDI project.", "Built full-stack applications with Django.", "Managed inter-governmental integrations with strict firewall and VPN policies."]),
    ("11/2017 – 03/2020", "Systems Branch Officer (Reservist)", "Air Force General Hospital · Cairo, Egypt", ["Led the computer science department and technical support.", "Developed internal web and desktop applications for hospital systems."]),
]
EDU = [
    ("10/2025 – Present", "Master's degree in GeoAI (GIS with AI)", "Faculty of Computers and Information, Zagazig University"),
    ("09/2023 – 03/2024", "Machine Learning & AI diploma", "AMIT"),
    ("03/2020 – 06/2020", "Open Source Full Stack Python diploma", "Information Technology Institute (ITI)"),
    ("09/2013 – 09/2017", "Bachelor of Computer Science", "Faculty of Computers and Information, Zagazig University"),
]
TOPCERTS = [("PMP", "Project Management Professional", "PMI"), ("AI", "Machine Learning & AI diploma", "AMIT"), ("OCI", "Oracle Cloud Infrastructure Associate", "Oracle"), ("ITI", "Open Source Full Stack Python diploma", "Information Technology Institute"), ("GIS", "Imagery, remote sensing & ArcGIS Pro", "Esri")]
CERTS = [
    ("pmp-certificate", "Project Management Professional (PMP)"), ("pmi-certification", "PMI certification record"), ("amit", "Machine Learning & AI diploma (AMIT)"),
    ("oci-oracle", "Oracle Cloud Infrastructure Associate"), ("iti", "Open Source Full Stack Python diploma (ITI)"), ("esri-cert", "Esri certificate"),
    ("accessing-satellite-data-for-analysis-using-arcgis-pro", "Accessing Satellite Data Using ArcGIS Pro"), ("getting-started-with-imagery-and-remote-sensing", "Getting Started with Imagery & Remote Sensing"),
    ("gis-basics-certificate", "GIS Basics"), ("mahara-tech", "Mahara Tech Advanced Development"), ("advanced-management-skills", "Advanced Management Skills"),
    ("strategic-decision-making", "Strategic Decision Making"), ("effective-business-communication", "Effective Business Communication"), ("cww", "CWW Professional Development"),
    ("sce", "SCE Professional Training"), ("certificate-of-appreciation-2021", "Certificate of Appreciation 2021"), ("certificate-of-appreciation-2023", "Certificate of Appreciation 2023"),
    ("thanks", "Certificate of Thanks"), ("thanks2", "Certificate of Thanks"), ("thanks-4", "Certificate of Recognition"), ("thanks-5", "Certificate of Recognition"),
]
PRESS = [
    ("El Watan", "March 2023", "https://www.elwatannews.com/news/details/6499316", "«مشروعات الرقمنة» تخفض «التعديات» إلى النصف"),
    ("Al-Dostor", "2023", "https://www.dostor.org/4344845", "جامعيون عن المنظومة المعلوماتية للتخطيط العمراني"),
    ("Akhbar El-Yom", "2023", "https://akhbarelyom.com/news/newdetails/4044924/1/", "الأخبار مع طلاب الأزهر بمركز البنية المعلوماتية المكانية"),
    ("Al-Ahram", "March 2023", "https://gate.ahram.org.eg/daily/NewsPrint/892553.aspx", "خطوات سريعة نحو التحول الرقمي"),
]
FAQ = [
    ("Who is Ahmed Shehta?", "Ahmed Shehta (أحمد شحته) is an AI Engineer and PMP-certified Technical Project Lead based in Jeddah, Saudi Arabia. He builds agentic systems, Document AI, private LLM assistants and GeoAI for holding groups, enterprises and national-scale government projects in Saudi Arabia and Egypt."),
    ("What is Ahmed Shehta working on now?", "He is building an agentic ERP for a holding group, where AI agents support everyone from the board of directors to each employee across its companies."),
    ("What national projects has he worked on?", "He was project manager and Scrum Master for Egypt's National Spatial Data Infrastructure (NSDI) portal, and has led national e-government, GIS and digitisation projects in Egypt and Saudi Arabia."),
    ("Is his name spelled Shehta or Shehata?", "Shehta. His name is Ahmed Shehta (أحمد شحته). He is a different person from others named Ahmed Shehata."),
    ("How can I work with Ahmed Shehta?", "Send a message through the contact form on ahmedshehta.online or reach him on WhatsApp or LinkedIn. He works with teams in Saudi Arabia, the GCC and Egypt."),
]

NAV = [("Work", "/projects/"), ("Services", "/services/"), ("About", "/about/"), ("Press", "/press/"), ("GhostShield", "/ghostshield/")]
NAV_AR = [("المشاريع", "/projects/"), ("الخدمات", "/services/"), ("عنّي", "/about/"), ("الصحافة", "/press/")]

# ---------------------------------------------------------------- layout
def ld(graph):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")) + "</script>"


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}


def head(path, title, desc, graph, lang="en", alt=None, og_type="website", image=OG):
    url = SITE + path
    alts = ""
    if alt:
        alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{u}">' for l, u in alt) + f'<link rel="alternate" hreflang="x-default" href="{SITE}/">'
    return f'''<!DOCTYPE html>
<html lang="{lang}"{' dir="rtl"' if lang == "ar" else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="Ahmed Shehta">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">{alts}
<meta name="theme-color" content="#ffd400">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Ahmed Shehta">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{image}">
<meta property="og:locale" content="{'ar_SA' if lang == 'ar' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}{image}">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@700;800;900&family=Inter:wght@400;500;600&family=IBM+Plex+Sans+Arabic:wght@500;700&display=swap">
<link rel="stylesheet" href="/assets/site.css?v={ASSET_V}">
{ld(graph)}
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA}');</script>
</head>
<body>
'''


def header(active, lang="en"):
    nav = NAV_AR if lang == "ar" else NAV
    links = "".join(f'<a href="{u}"{" aria-current=\"page\"" if u == active else ""}>{n}</a>' for n, u in nav)
    other = '<a class="lang" href="/" hreflang="en" lang="en">English</a>' if lang == "ar" else '<a class="lang" href="/ar/" hreflang="ar" lang="ar">عربي</a>'
    cta = "تواصل معي" if lang == "ar" else "Book a call"
    home = "/ar/" if lang == "ar" else "/"
    return f'''<a class="skip" href="#main">{'تخطي للمحتوى' if lang == 'ar' else 'Skip to content'}</a>
<header><div class="nav">
 <a class="brand" href="{home}"><img class="lg lgd" src="/assets/img/logo-dark.png" alt="" width="34" height="38"><img class="lg lgl" src="/assets/img/logo-light.png" alt="" width="34" height="38">Ahmed Shehta</a>
 <nav aria-label="Main">{links}</nav>
 {other}
 <a class="btn p" href="{home}#contact">{cta}</a>
</div></header>
<main id="main">
'''


def footer(lang="en"):
    ar = lang == "ar"
    return f'''</main>
<footer><span style="display:flex;gap:10px;align-items:center"><img class="lg lgd" src="/assets/img/logo-dark.png" alt="" style="height:26px;width:auto"><img class="lg lgl" src="/assets/img/logo-light.png" alt="" style="height:26px;width:auto">© 2026 Ahmed Shehta · أحمد شحته</span>
<span style="display:flex;gap:14px;flex-wrap:wrap"><a href="{LINKEDIN}" rel="me noopener">LinkedIn</a><a href="{GITHUB}" rel="me noopener">GitHub</a><a href="{FACEBOOK}" rel="me noopener">Facebook</a><a href="{UPWORK}" rel="me noopener">Upwork</a><a href="{CV}">{'السيرة الذاتية' if ar else 'CV (PDF)'}</a></span>
<span class="coord">Jeddah · 21.5433° N, 39.1728° E</span></footer>
<script src="/assets/site.js?v={ASSET_V}" defer></script>
</body>
</html>
'''


def contact(lang="en"):
    ar = lang == "ar"
    t = (lambda en, a: a if ar else en)
    return f'''<section class="band contact" id="contact">
 <div class="w cgrid">
  <div><h2>{t("Have a project that needs AI to actually ship?", "عندك مشروع محتاج AI يشتغل بجد؟")}</h2>
   <p style="font-size:18px;max-width:46ch">{t("Send a message, reach me on WhatsApp, or ask the AI above and leave your email.", "ابعت رسالة، أو كلّمني على واتساب، أو اسأل الـ AI وسيب إيميلك.")}</p>
   <div class="cta" style="margin-bottom:0"><a class="btn p" href="{WHATSAPP}" rel="noopener">{t("Message on WhatsApp", "كلّمني على واتساب")}</a><a class="btn" href="{CV}">{t("Download CV", "تحميل السيرة الذاتية")}</a></div>
   <div class="cways"><a href="{LINKEDIN}" rel="me noopener">LinkedIn</a><a href="{GITHUB}" rel="me noopener">GitHub</a><a href="{UPWORK}" rel="me noopener">Upwork</a></div>
  </div>
  <form class="cform" id="cf" aria-label="{t('Contact form', 'نموذج التواصل')}" novalidate>
   <input id="cn" name="name" autocomplete="name" placeholder="{t('Your name', 'اسمك')}" aria-label="{t('Your name', 'اسمك')}">
   <input id="ce" name="email" type="email" autocomplete="email" placeholder="{t('Your email', 'إيميلك')}" aria-label="{t('Your email', 'إيميلك')}">
   <input id="cp" name="phone" type="tel" autocomplete="tel" placeholder="{t('Phone (optional)', 'رقم التليفون (اختياري)')}" aria-label="{t('Phone (optional)', 'رقم التليفون (اختياري)')}">
   <input id="cj" name="subject" placeholder="{t('Subject', 'الموضوع')}" aria-label="{t('Subject', 'الموضوع')}">
   <textarea id="cm" name="message" placeholder="{t('What are you working on?', 'بتشتغل على إيه؟')}" aria-label="{t('Message', 'الرسالة')}"></textarea>
   <button class="btn p" type="submit">{t('Send message', 'إرسال')}</button><small id="cs" role="status" style="min-height:1.2em"></small>
  </form>
 </div>
</section>
'''


def case_card(c, link=True):
    tags = "".join(f"<span>{e(t)}</span>" for t in c["tags"])
    return f'''<article class="case{' big' if c.get('big') else ''}"><div class="vis" data-vis="{c['vis']}" aria-hidden="true"></div><div><h3><a href="/projects/{c['slug']}/">{e(c['title'])}</a></h3><p class="mut" style="margin-bottom:12px">{e(c['short'])}</p><div class="tags">{tags}</div></div><div class="res"><span>{e(c['tags'][0])}</span><span style="font-weight:700;color:var(--ink)">Case study →</span></div></article>'''


def other_list():
    rows = []
    for n, d, c, t, u in OTHER:
        name = f'<a href="{u}"{" rel=\"noopener\"" if u.startswith("http") else ""}>{e(n)}</a>' if u else e(n)
        rows.append(f'<li data-c="{c}"><b>{name}</b><span>{e(d)}</span><em>{e(t)}</em></li>')
    return "".join(rows)


FILTERS = '<div class="filt" id="filt" role="group" aria-label="Filter projects"><button aria-pressed="true" data-f="all">All</button><button aria-pressed="false" data-f="ai">AI</button><button aria-pressed="false" data-f="geo">GIS &amp; GeoAI</button><button aria-pressed="false" data-f="tool">Tools</button></div>'


def write(path, content):
    out = os.path.join(ROOT, path.lstrip("/"))
    if out.endswith("/"):
        out = out + "index.html"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(content)


# ---------------------------------------------------------------- pages
def home():
    desc = "Ahmed Shehta (أحمد شحته) is an AI Engineer and PMP-certified Technical Project Lead in Jeddah, Saudi Arabia, building agentic systems, Document AI, private LLM assistants and GeoAI for enterprises and national projects."
    title = "Ahmed Shehta – AI Engineer & Technical Project Lead (PMP)"
    graph = [PERSON, WEBSITE,
             {"@type": "ProfilePage", "@id": SITE + "/#profilepage", "url": SITE + "/", "name": title, "inLanguage": "en", "dateModified": TODAY, "mainEntity": {"@id": PERSON_ID}},
             {"@type": "FAQPage", "@id": SITE + "/#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
    svc = "".join(f'<div><span class="n" data-ic="{i}"></span><h3>{e(n)}</h3><p>{e(d)}</p></div>' for i, n, d, _ in SERVICES[:6])
    certs = "".join(f"<div><i>{a}</i><b>{e(b)}</b><small>{e(c)}</small></div>" for a, b, c in TOPCERTS)
    press = "".join(f'<a href="{u}" rel="noopener"><b>{e(n)}</b><span>{e(t)}</span></a>' for n, _, u, t in PRESS)
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    body = head("/", title, desc, graph, alt=[("en", "/"), ("ar", "/ar/")], og_type="profile") + header("/") + f'''
<section class="hero" id="top">
 <svg id="topo" aria-hidden="true"></svg>
 <div class="band w hgrid">
  <div>
   <div class="kick"><b></b>Now building an agentic ERP · open to AI projects</div>
   <h1>I build AI that <mark>runs real organisations.</mark></h1>
   <p class="lead"><strong>Ahmed Shehta</strong> is an AI Engineer and PMP-certified Technical Project Lead building agentic systems, Document AI and GeoAI for holding groups, enterprises and national-scale government projects. From the boardroom to the last employee.</p>
   <div class="cta"><a class="btn p" href="/projects/">See the work</a><a class="btn" href="#ask">Ask my AI about me</a></div>
   <div class="stats" style="margin:0">
    <div><b>4+</b>years building AI</div>
    <div><b>10+</b>years on national projects</div>
    <div><b>PMP</b>certified lead</div>
    <div><b>20+</b>certificates</div>
   </div>
  </div>
  <div class="card">
   <div class="ph"><picture><source srcset="/assets/img/ahmed-shehta.webp" type="image/webp"><img src="{PHOTO}" alt="Ahmed Shehta, AI Engineer and Technical Project Lead" width="800" height="800" fetchpriority="high"></picture><span class="pin">Jeddah · 21.54°N 39.17°E</span></div>
   <div class="meta">
    <div class="nm">Ahmed Shehta</div><div class="ar" lang="ar">أحمد شحته</div>
    <div class="rl">AI Engineer · Technical Project Lead (PMP) · GeoAI</div>
    <div class="bar" aria-hidden="true"></div>
   </div>
  </div>
 </div>
</section>

<div class="strip" aria-hidden="true"><div>
 {"".join(f"<span>{x}</span>" for x in ["Agentic ERP", "AI agents", "Document AI", "Arabic LLMs", "Private RAG", "Voice agents", "GeoAI", "AI delivery (PMP)"] * 2)}
</div></div>

<section class="band" id="work"><div class="w">
 <h2>Selected work</h2>
 <p class="mut">AI systems built for real organisations, from a holding group's operations to national spatial data.</p>
 <div class="wgrid">{"".join(case_card(c) for c in CASES)}</div>
</div></section>

<section class="band" id="all" style="padding-top:0"><div class="w">
 <div class="ahead"><h2>More projects</h2>{FILTERS}</div>
 <ul class="plist" id="plist">{other_list()}</ul>
</div></section>

<section class="band ask" id="ask"><div class="w agrid">
 <div>
  <h2>Don't read my CV. <mark>Ask it.</mark></h2>
  <p class="lead">Ask about my projects, experience or services. The assistant answers from what is on this site, and you can leave your email to talk to me directly.</p>
 </div>
 <div class="console" role="region" aria-label="Ask my AI">
  <div class="top"><i></i><i></i><i></i></div>
  <div id="log" aria-live="polite"><div class="msg a"><b>AI ·</b> Hi, I answer questions about Ahmed Shehta's work. What would you like to know?</div></div>
  <div class="chips" id="chips"></div>
  <form class="inp" id="f"><input id="qin" placeholder="Ask anything about my work…" aria-label="Your question" autocomplete="off"><button aria-label="Send">→</button></form>
  <form class="lead-cap" id="lead"><input type="email" placeholder="Your email" aria-label="Your email" autocomplete="email"><button>Contact me</button></form>
 </div>
</div></section>

<section class="band svc" id="services"><div class="w">
 <h2>How I can help</h2>
 <p style="color:color-mix(in srgb,var(--bg) 70%,var(--ink))">For government entities, enterprises and holding groups who need AI delivered, not just prototyped.</p>
 <div class="sgrid">{svc}</div>
 <div class="cta" style="margin-bottom:0"><a class="btn y" href="/services/">All services</a><a class="btn" href="#contact">Start a conversation</a></div>
</div></section>

<section class="band" id="journey"><div class="w">
 <h2>The route so far</h2>
 <p class="mut">From hospital systems in Cairo to national platforms and agentic AI in Saudi Arabia.</p>
 <div class="route"><ol>
  <li><div class="yr">2017</div><h3>Air Force General Hospital</h3><p>Systems Branch Officer, Cairo</p></li>
  <li><div class="yr">2022</div><h3>EDGE-Pro · NSDI</h3><p>PM &amp; Scrum Master for Egypt's National Spatial Data Infrastructure</p></li>
  <li><div class="yr">2024</div><h3>AI diploma · Projects Manager</h3><p>Four national projects across Egypt and KSA</p></li>
  <li><div class="yr">2025</div><h3>Alqotr · Riyadh</h3><p>Project Manager, national GIS and digitisation</p></li>
  <li class="now"><div class="yr">Now</div><h3>Jeddah · AI lead</h3><p>Agentic ERP, AI archiving and geoportals. Master's in GeoAI.</p></li>
 </ol></div>
 <p style="margin-top:24px"><a class="btn" href="/about/">Full experience</a></p>
</div></section>

<section class="band" id="certificates" style="background:var(--paper)"><div class="w">
 <h2>Certificates</h2>
 <p class="mut">20+ certificates, diplomas and awards. The ones that matter most first.</p>
 <div class="cgr">{certs}</div>
 <p style="margin-top:20px"><a class="btn" href="/about/#certificates">See all certificates</a></p>
</div></section>

<section class="band" id="press"><div class="w">
 <h2>In the press</h2>
 <p class="mut">Egyptian national press, 2023: student visits to the National Spatial Data Infrastructure centre, where Ahmed led the project.</p>
 <div class="pgrid">
  <figure class="pbig"><picture><source srcset="/assets/img/press-nsdi-students-briefing.webp" type="image/webp"><img src="/assets/img/press-nsdi-students-briefing.jpg" alt="Ahmed Shehta briefing university students at the national spatial data infrastructure centre" width="779" height="440" loading="lazy"></picture><figcaption>Briefing university students on the national spatial data platform, 2023. <span>Press photo</span></figcaption></figure>
  <div class="pside">
   <figure><picture><source srcset="/assets/img/press-nsdi-operations-centre.webp" type="image/webp"><img src="/assets/img/press-nsdi-operations-centre.jpg" alt="Ahmed Shehta at the spatial data infrastructure operations centre" width="600" height="400" loading="lazy"></picture><figcaption>At the NSDI operations centre. <span>Press photo</span></figcaption></figure>
   <blockquote dir="rtl" lang="ar">«المشروع يستهدف ترشيد أوجه الإنفاق الحكومي»<cite>المهندس أحمد شحتة، مدير المشروع · <a href="https://www.dostor.org/4344845" rel="noopener" style="color:inherit">الدستور</a></cite></blockquote>
  </div>
 </div>
 <div class="press">{press}</div>
 <p style="margin-top:20px"><a class="btn" href="/press/">Press kit</a></p>
</div></section>

<section class="band faq" id="faq" style="background:var(--paper)"><div class="w" style="max-width:900px">
 <h2>Questions people ask</h2>
 {faq}
</div></section>
''' + contact() + footer()
    write("/", body)


def arabic():
    desc = "أحمد شحته مهندس ذكاء اصطناعي وقائد مشاريع تقنية معتمد PMP في جدة، بيبني وكلاء AI وأنظمة ERP ذكية وأرشفة ذكية وحلول GeoAI للشركات القابضة والجهات الحكومية في السعودية ومصر."
    title = "أحمد شحته – مهندس ذكاء اصطناعي وقائد مشاريع تقنية (PMP)"
    graph = [PERSON, WEBSITE, {"@type": "ProfilePage", "@id": SITE + "/ar/#profilepage", "url": SITE + "/ar/", "name": title, "inLanguage": "ar", "dateModified": TODAY, "mainEntity": {"@id": PERSON_ID}}]
    svc_ar = [("flow", "وكلاء AI وأنظمة ERP ذكية", "وكلاء ذكاء اصطناعي بيخلّصوا الموافقات والتقارير والشغل اليومي في الشركة، والقرار في إيد الناس."),
              ("doc", "الأرشفة الذكية", "قراءة المستندات العربي والإنجليزي (OCR) والبحث في الأرشيف بالكلام العادي."),
              ("chat", "مساعد مؤسسي خاص (RAG)", "شات بوت على بيانات الجهة، يشتغل من غير إنترنت لو السياسات بتطلب كده."),
              ("mic", "وكلاء صوت", "تعرّف على الكلام وتحويل النص لصوت مع LLM، مربوط بأنظمة البيع وخدمة العملاء."),
              ("map", "GeoAI", "استخراج المباني والتعديات من صور الأقمار الصناعية والطيران وربطها بالـ GIS."),
              ("flag", "إدارة مشاريع الـ AI (PMP)", "من النطاق والخطة لحد التسليم، للجهات الحكومية والشركات.")]
    svc = "".join(f'<div><span class="n" data-ic="{i}"></span><h3>{n}</h3><p>{d}</p></div>' for i, n, d in svc_ar)
    work_ar = [("agentic-erp", "نظام ERP بوكلاء AI لشركة قابضة", "وكلاء ذكاء اصطناعي جوّه نظام الـ ERP بيخدموا من مجلس الإدارة لحد آخر موظف."),
               ("smart-archive-system", "نظام الأرشفة الذكية", "OCR و LLMs وبحث دلالي في الأرشيف الورقي."),
               ("offline-enterprise-rag-chatbot", "شات بوت مؤسسي من غير إنترنت", "RAG على بيانات الجهة باستخدام Weaviate ونماذج محلية."),
               ("drive-thru-ai-agent", "وكيل صوتي للدرايف ثرو", "طلبات بالصوت من الأول للآخر مربوطة بنظام البيع."),
               ("ai-building-detection", "كشف المباني بالذكاء الاصطناعي", "YOLOv8 على صور الأقمار الصناعية والنتايج طبقات GIS."),
               ("nsdi-geo-portal", "بوابة البنية المعلوماتية المكانية (مصر)", "مدير مشروع وScrum Master لبوابة البيانات المكانية الوطنية.")]
    work = "".join(f'<li data-c="ai"><b><a href="/projects/{s}/" hreflang="en">{n}</a></b><span>{d}</span><em>English</em></li>' for s, n, d in work_ar)
    body = head("/ar/", title, desc, graph, lang="ar", alt=[("en", "/"), ("ar", "/ar/")], og_type="profile") + header("/ar/", "ar") + f'''
<section class="hero" id="top">
 <svg id="topo" aria-hidden="true"></svg>
 <div class="band w hgrid">
  <div>
   <div class="kick"><b></b>بشتغل دلوقتي على نظام ERP بوكلاء AI</div>
   <h1>ببني ذكاء اصطناعي <mark>بيشغّل مؤسسات حقيقية.</mark></h1>
   <p class="lead"><strong>أحمد شحته</strong> مهندس ذكاء اصطناعي وقائد مشاريع تقنية معتمد PMP، بيبني وكلاء AI وأنظمة أرشفة ذكية وحلول GeoAI للشركات القابضة والجهات الحكومية والمشاريع الوطنية. من مجلس الإدارة لحد آخر موظف.</p>
   <div class="cta"><a class="btn p" href="#work">شوف الشغل</a><a class="btn" href="#contact">تواصل معي</a></div>
   <div class="stats">
    <div><b>+4</b>سنين في الذكاء الاصطناعي</div>
    <div><b>+10</b>سنين في المشاريع الوطنية</div>
    <div><b>PMP</b>معتمد</div>
    <div><b>+20</b>شهادة</div>
   </div>
  </div>
  <div class="card">
   <div class="ph"><picture><source srcset="/assets/img/ahmed-shehta.webp" type="image/webp"><img src="{PHOTO}" alt="أحمد شحته، مهندس ذكاء اصطناعي" width="800" height="800" fetchpriority="high"></picture><span class="pin">جدة · <bdi dir="ltr">21.54°N 39.17°E</bdi></span></div>
   <div class="meta"><div class="nm">أحمد شحته</div><div class="ar" lang="en" dir="ltr">Ahmed Shehta</div><div class="rl">مهندس ذكاء اصطناعي · قائد مشاريع تقنية (PMP) · GeoAI</div><div class="bar" aria-hidden="true"></div></div>
  </div>
 </div>
</section>

<section class="band" id="work"><div class="w">
 <h2>أهم الشغل</h2>
 <p class="mut">تفاصيل كل مشروع بالإنجليزي في صفحته.</p>
 <ul class="plist">{work}</ul>
</div></section>

<section class="band svc" id="services"><div class="w">
 <h2>أقدر أساعدك في إيه</h2>
 <p style="color:color-mix(in srgb,var(--bg) 70%,var(--ink))">للجهات الحكومية والشركات والمجموعات القابضة اللي محتاجة AI يتنفذ فعلاً.</p>
 <div class="sgrid">{svc}</div>
</div></section>

<section class="band" id="press"><div class="w">
 <h2>في الصحافة</h2>
 <p class="mut">الصحافة المصرية، 2023: زيارات طلاب الجامعات لمركز البنية المعلوماتية المكانية، وأحمد كان مدير المشروع.</p>
 <div class="press">{"".join(f'<a href="{u}" rel="noopener"><b>{e(n)}</b><span>{e(t)}</span></a>' for n, _, u, t in PRESS)}</div>
</div></section>
''' + contact("ar") + footer("ar")
    write("/ar/", body)


def services():
    title = "AI services – Ahmed Shehta"
    desc = "AI services by Ahmed Shehta: agentic systems and AI-powered ERP, Document AI and smart archiving, private RAG assistants, voice AI agents, GeoAI and PMP-led AI project delivery."
    graph = [PERSON, WEBSITE, crumbs_ld([("Home", "/"), ("Services", "/services/")]),
             {"@type": "Service", "@id": SITE + "/services/#services", "name": "AI engineering and delivery services", "provider": {"@id": PERSON_ID}, "areaServed": ["Saudi Arabia", "GCC", "Egypt"],
              "hasOfferCatalog": {"@type": "OfferCatalog", "name": "AI services", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "description": d}} for _, n, d, _ in SERVICES]}}]
    rows = "".join(f'<article id="s{i}"><span class="n" data-ic="{ic}"></span><div><h2 style="font-size:24px;margin:0 0 6px">{e(n)}</h2><p class="mut" style="margin:0">{e(d)}</p></div><ul>{"".join(f"<li>{e(x)}</li>" for x in pts)}</ul></article>' for i, (ic, n, d, pts) in enumerate(SERVICES))
    body = head("/services/", title, desc, graph) + header("/services/") + f'''
<section class="band phead"><div class="w">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / Services</nav>
 <h1>AI that gets <mark>delivered.</mark></h1>
 <p class="lead">Ahmed Shehta helps holding groups, enterprises and government entities in Saudi Arabia, the GCC and Egypt design and deliver AI systems, from agentic ERP to Document AI and GeoAI, with PMP-level project delivery.</p>
</div></section>
<section class="band" style="padding-top:20px"><div class="w"><div class="svlist">{rows}</div></div></section>
''' + contact() + footer()
    write("/services/", body)


def projects_index():
    title = "Projects – Ahmed Shehta"
    desc = "AI and GIS projects by Ahmed Shehta: agentic ERP, smart archiving with OCR and LLMs, offline RAG chatbot, drive-thru voice agent, AI building detection and Egypt's NSDI geo portal."
    graph = [PERSON, WEBSITE, crumbs_ld([("Home", "/"), ("Projects", "/projects/")]),
             {"@type": "ItemList", "name": "Projects by Ahmed Shehta", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/projects/{c['slug']}/", "name": c["title"]} for i, c in enumerate(CASES)]}]
    body = head("/projects/", title, desc, graph) + header("/projects/") + f'''
<section class="band phead"><div class="w">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / Projects</nav>
 <h1>Projects</h1>
 <p class="lead">Case studies of AI systems Ahmed Shehta has built and led, followed by smaller tools and GIS projects.</p>
</div></section>
<section class="band"><div class="w"><div class="wgrid" style="margin-top:0">{"".join(case_card(c) for c in CASES)}</div></div></section>
<section class="band" id="all" style="padding-top:0"><div class="w">
 <div class="ahead"><h2>More projects</h2>{FILTERS}</div>
 <ul class="plist" id="plist">{other_list()}</ul>
</div></section>
''' + contact() + footer()
    write("/projects/", body)


def case_page(c, i):
    path = f"/projects/{c['slug']}/"
    title = f"{c['title']} – Ahmed Shehta"
    desc = c["answer"][:300]
    graph = [PERSON, WEBSITE, crumbs_ld([("Home", "/"), ("Projects", "/projects/"), (c["title"], path)]),
             {"@type": "CreativeWork", "@id": SITE + path + "#project", "name": c["title"], "description": c["answer"], "url": SITE + path, "creator": {"@id": PERSON_ID}, "keywords": ", ".join(c["tags"]), "dateModified": TODAY,
              **({"image": f"{SITE}/assets/img/projects/{c['shot'][0]}.webp"} if c["shot"] else {})}]
    facts = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in c["facts"])
    sections = "".join(f"<h2>{e(h)}</h2><p>{e(p)}</p>" for h, p in c["body"])
    shot = f'<figure class="shot"><img src="/assets/img/projects/{c["shot"][0]}.webp" alt="{e(c["shot"][1])}" loading="lazy"><figcaption>{e(c["shot"][1])}</figcaption></figure>' if c["shot"] else f'<div class="case" style="padding:0;border:0"><div class="vis" data-vis="{c["vis"]}" style="height:260px" aria-hidden="true"></div></div>'
    nxt = CASES[(i + 1) % len(CASES)]
    body = head(path, title, desc, graph, og_type="article") + header("/projects/") + f'''
<section class="band phead"><div class="w">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/projects/">Projects</a> / {e(c['title'])}</nav>
 <h1>{e(c['title'])}</h1>
 <p class="lead">{e(c['answer'])}</p>
 <div class="tags case" style="padding:0;border:0;display:flex">{"".join(f"<span>{e(t)}</span>" for t in c['tags'])}</div>
</div></section>
<section class="band"><div class="w prose">
 <dl class="facts">{facts}</dl>
 {shot}
 {sections}
 <p style="margin-top:2em"><a class="btn p" href="/#contact">Talk about a similar project</a> <a class="btn" href="/projects/{nxt['slug']}/">Next: {e(nxt['title'])}</a></p>
 <p class="mut" style="font-size:14px">Last updated {TODAY}</p>
</div></section>
''' + footer()
    write(path, body)


def about():
    title = "About Ahmed Shehta – experience, education and certificates"
    desc = "Ahmed Shehta's background: AI Engineer and Technical Project Lead (PMP) with 10+ years on national projects in Egypt and Saudi Arabia, a Master's in GeoAI in progress and 20+ certificates."
    graph = [PERSON, WEBSITE, crumbs_ld([("Home", "/"), ("About", "/about/")]), {"@type": "AboutPage", "url": SITE + "/about/", "name": title, "mainEntity": {"@id": PERSON_ID}, "dateModified": TODAY}]
    xp = "".join(f'<article><div class="when">{e(w)}</div><div><h3>{e(r)}</h3><div class="mut">{e(o)}</div><ul>{"".join(f"<li>{e(x)}</li>" for x in pts)}</ul></div></article>' for w, r, o, pts in XP)
    edu = "".join(f'<article><div class="when">{e(w)}</div><div><h3>{e(n)}</h3><div class="mut">{e(o)}</div></div></article>' for w, n, o in EDU)
    certs = "".join(f'<a href="/assets/img/certs/{s}.webp"><img src="/assets/img/certs/{s}.webp" alt="{e(n)} certificate of Ahmed Shehta" loading="lazy"><span>{e(n)}</span></a>' for s, n in CERTS)
    body = head("/about/", title, desc, graph) + header("/about/") + f'''
<section class="band phead"><div class="w">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / About</nav>
 <h1>About Ahmed Shehta</h1>
 <p class="lead">Ahmed Shehta (أحمد شحته) is an AI Engineer and PMP-certified Technical Project Lead based in Jeddah, Saudi Arabia. He has spent 4+ years building AI across documents, language, speech, vision and maps, and 10+ years delivering national-scale projects in Egypt and Saudi Arabia. Today he is building an agentic ERP that brings AI agents to every level of a holding group.</p>
 <div class="cta"><a class="btn p" href="{CV}">Download CV (PDF)</a><a class="btn" href="/#contact">Contact</a></div>
</div></section>
<section class="band"><div class="w"><h2>Experience</h2><div class="xp">{xp}</div></div></section>
<section class="band" style="padding-top:0"><div class="w"><h2>Education</h2><div class="xp">{edu}</div></div></section>
<section class="band" id="certificates" style="background:var(--paper)"><div class="w"><h2>Certificates and awards</h2><p class="mut">Tap a certificate to open it.</p><div class="certimgs">{certs}</div></div></section>
<section class="band"><div class="w"><h2>Skills</h2><p class="lead" style="max-width:none">AI agents and LLM orchestration · RAG and vector databases (Weaviate, pgvector, FAISS) · OCR and Document AI · speech (ASR/TTS) · computer vision (YOLOv8) · GeoAI and GIS (ArcGIS Pro, QGIS, PostGIS) · Python, FastAPI, Django · Docker, Kubernetes, CI/CD · Agile, Scrum and PMP project delivery · Arabic and English.</p></div></section>
''' + footer()
    write("/about/", body)


def press_page():
    title = "Press kit – Ahmed Shehta"
    desc = "Press kit for Ahmed Shehta (أحمد شحته): official photos, short and long bios in English and Arabic, name spelling, press coverage and contact."
    graph = [PERSON, WEBSITE, crumbs_ld([("Home", "/"), ("Press", "/press/")])]
    short_en = "Ahmed Shehta is an AI Engineer and PMP-certified Technical Project Lead based in Jeddah, Saudi Arabia. He builds agentic systems, Document AI and GeoAI for holding groups, enterprises and national government projects in Saudi Arabia and Egypt."
    long_en = short_en + " He was project manager and Scrum Master for Egypt's National Spatial Data Infrastructure portal, has led national e-government and GIS projects across Egypt and Saudi Arabia, and is currently building an agentic ERP that brings AI agents to every level of a holding group. He holds the PMP certification and a Machine Learning and AI diploma, and is pursuing a Master's degree in GeoAI at Zagazig University."
    short_ar = "أحمد شحته مهندس ذكاء اصطناعي وقائد مشاريع تقنية معتمد PMP، مقيم في جدة بالمملكة العربية السعودية. يبني وكلاء ذكاء اصطناعي وحلول أرشفة ذكية وGeoAI للمجموعات القابضة والشركات والمشاريع الحكومية في السعودية ومصر."
    cov = "".join(f'<li><a href="{u}" rel="noopener">{e(n)}, {e(d)}</a>: <span lang="ar">{e(t)}</span></li>' for n, d, u, t in PRESS)
    body = head("/press/", title, desc, graph) + header("/press/") + f'''
<section class="band phead"><div class="w">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / Press</nav>
 <h1>Press kit</h1>
 <p class="lead">Everything a journalist or event organiser needs to write about Ahmed Shehta accurately.</p>
</div></section>
<section class="band"><div class="w prose" style="max-width:900px">
 <h2>Name</h2>
 <p><strong>Ahmed Shehta</strong> in English (not "Shehata") and <strong lang="ar">أحمد شحته</strong> in Arabic. Earlier coverage also used <span lang="ar">أحمد شحتة</span>.</p>
 <h2>Photos</h2>
 <div class="dl">
  <figure><img src="/assets/img/ahmed-shehta.webp" alt="Ahmed Shehta official portrait" loading="lazy"><figcaption>Official portrait <a href="{PHOTO}">Download</a></figcaption></figure>
  <figure><img src="/assets/img/press-nsdi-students-briefing.webp" alt="Ahmed Shehta briefing students at the NSDI centre" loading="lazy" style="object-position:center"><figcaption>NSDI centre, 2023 (press photo)</figcaption></figure>
 </div>
 <h2>Short bio</h2>
 <div class="bio" id="b1">{e(short_en)}</div><button class="copy" data-copy="b1">Copy</button>
 <h2>Long bio</h2>
 <div class="bio" id="b2">{e(long_en)}</div><button class="copy" data-copy="b2">Copy</button>
 <h2>Arabic bio</h2>
 <div class="bio" id="b3" dir="rtl" lang="ar">{e(short_ar)}</div><button class="copy" data-copy="b3">نسخ</button>
 <h2>Topics he can speak on</h2>
 <ul><li>AI agents and agentic ERP in large organisations</li><li>Document AI and digitising government archives</li><li>Private, on-premise LLMs and data sovereignty</li><li>GeoAI and national spatial data</li><li>Delivering AI projects in government (PMP)</li></ul>
 <h2>Coverage</h2>
 <ul>{cov}</ul>
 <h2>Contact</h2>
 <p>Use the <a href="/#contact">contact form</a>, <a href="{WHATSAPP}" rel="noopener">WhatsApp</a> or <a href="{LINKEDIN}" rel="me noopener">LinkedIn</a>.</p>
</div></section>
''' + footer()
    write("/press/", body)


def notfound():
    body = head("/404.html", "Page not found – Ahmed Shehta", "This page does not exist.", [WEBSITE]).replace('content="index, follow, max-image-preview:large"', 'content="noindex"') + header("") + '''
<section class="band phead"><div class="w"><h1>This page isn't on the map.</h1><p class="lead">The link may be old. Try the <a href="/">home page</a>, <a href="/projects/">projects</a> or <a href="/services/">services</a>.</p></div></section>
''' + footer()
    write("/404.html", body)


def sitemap():
    pages = ["/", "/ar/", "/services/", "/projects/"] + [f"/projects/{c['slug']}/" for c in CASES] + ["/about/", "/press/", "/ghostshield/"]
    imgs = {"/": [PHOTO, "/assets/img/press-nsdi-students-briefing.jpg"], "/press/": [PHOTO]}
    for c in CASES:
        if c["shot"]:
            imgs[f"/projects/{c['slug']}/"] = [f"/assets/img/projects/{c['shot'][0]}.webp"]
    out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for p in pages:
        out.append(f"  <url>\n    <loc>{SITE}{p}</loc>\n    <lastmod>{TODAY}</lastmod>")
        if p in ("/", "/ar/"):
            out.append(f'    <xhtml:link rel="alternate" hreflang="en" href="{SITE}/"/>\n    <xhtml:link rel="alternate" hreflang="ar" href="{SITE}/ar/"/>')
        for im in imgs.get(p, []):
            out.append(f"    <image:image>\n      <image:loc>{SITE}{im}</image:loc>\n    </image:image>")
        out.append("  </url>")
    out.append("</urlset>\n")
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write("\n".join(out))


if __name__ == "__main__":
    home(); arabic(); services(); projects_index(); about(); press_page(); notfound(); sitemap()
    for i, c in enumerate(CASES):
        case_page(c, i)
    print("built")
