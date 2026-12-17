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
import re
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
YOUTUBE = "https://www.youtube.com/@ahmedshehta4089"
CALENDLY = "https://calendly.com/ashehta700/30min"
GH = GITHUB + "/"
ICONS = {"linkedin": "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z", "github": "M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12", "youtube": "M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z", "upwork": "M18.561 13.158c-1.102 0-2.135-.467-3.074-1.227l.228-1.076.008-.042c.207-1.143.849-3.06 2.839-3.06 1.492 0 2.703 1.212 2.703 2.703-.001 1.489-1.212 2.702-2.704 2.702zm0-8.14c-2.539 0-4.51 1.649-5.31 4.366-1.22-1.834-2.148-4.036-2.687-5.892H7.828v7.112c-.002 1.406-1.141 2.546-2.547 2.548-1.405-.002-2.543-1.143-2.545-2.548V3.492H0v7.112c0 2.914 2.37 5.303 5.281 5.303 2.913 0 5.283-2.389 5.283-5.303v-1.19c.529 1.107 1.182 2.229 1.974 3.221l-1.673 7.873h2.797l1.213-5.71c1.063.679 2.285 1.109 3.686 1.109 3 0 5.439-2.452 5.439-5.45 0-3-2.439-5.439-5.439-5.439z", "whatsapp": "M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z", "facebook": "M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z", "wikidata": "M0 4.583v14.833h.865V4.583zm1.788 0v14.833h2.653V4.583zm3.518 0v14.832H7.96V4.583zm3.547 0v14.834h.866V4.583zm1.789 0v14.833h.865V4.583zm1.759 0v14.834h2.653V4.583zm3.518 0v14.834h.923V4.583zm1.788 0v14.833h2.653V4.583zm3.64 0v14.834h.865V4.583zm1.788 0v14.834H24V4.583Z"}


def icon(n, size=20):
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" aria-hidden="true"><path fill="currentColor" d="{ICONS[n]}"/></svg>'


SOCIAL = [("LinkedIn", "linkedin", LINKEDIN), ("GitHub", "github", GITHUB), ("YouTube", "youtube", YOUTUBE), ("Upwork", "upwork", UPWORK), ("Facebook", "facebook", FACEBOOK), ("Wikidata", "wikidata", WIKIDATA)]


def social_icons():
    return "".join(f'<a href="{u}" rel="me noopener" target="_blank" aria-label="{n}" title="{n}">{icon(i)}</a>' for n, i, u in SOCIAL)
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
    "description": "AI Engineer and PMP-certified Technical Project Lead in Jeddah, Saudi Arabia. Builds agentic systems, Document AI, private LLM assistants and GeoAI for holding groups, enterprises and national-scale government projects. 18+ AI and GIS projects built and 10+ years delivering national projects in Egypt and Saudi Arabia.",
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
    "image": {"@type": "ImageObject", "url": SITE + PHOTO, "width": 620, "height": 826, "caption": "Ahmed Shehta (أحمد شحته)"},
    "subjectOf": [
        {"@type": "NewsArticle", "url": "https://www.elwatannews.com/news/details/6499316", "publisher": {"@type": "Organization", "name": "El Watan News"}, "datePublished": "2023-03-30", "inLanguage": "ar"},
        {"@type": "NewsArticle", "url": "https://www.dostor.org/4344845", "publisher": {"@type": "Organization", "name": "Al-Dostor"}, "inLanguage": "ar"},
        {"@type": "NewsArticle", "url": "https://akhbarelyom.com/news/newdetails/4044924/1/", "publisher": {"@type": "Organization", "name": "Akhbar El-Yom"}, "inLanguage": "ar"},
        {"@type": "NewsArticle", "url": "https://gate.ahram.org.eg/daily/NewsPrint/892553.aspx", "publisher": {"@type": "Organization", "name": "Al-Ahram"}, "datePublished": "2023-03-22", "inLanguage": "ar"},
    ],
    "sameAs": [LINKEDIN, GITHUB, YOUTUBE, FACEBOOK, UPWORK, WIKIDATA],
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
        "shot": None, "links": [], "yt": None,
        "ar": ("نظام ERP بوكلاء ذكاء اصطناعي لمجموعة قابضة", "وكلاء ذكاء اصطناعي داخل نظام الـ ERP يخدمون الجميع، من مجلس الإدارة إلى كل موظف في شركات المجموعة."),
    },
    {
        "slug": "smart-archive-system", "vis": "doc",
        "title": "Smart Archive System",
        "short": "OCR + LLMs + vector search that lets staff search large paper archives in plain language.",
        "tags": ["OCR", "LLMs", "Semantic search", "FastAPI"],
        "answer": "The Smart Archive System, built by Ahmed Shehta, turns scanned paper archives into a searchable knowledge base: OCR reads the documents, embeddings index them, and staff search or chat with the archive in plain language.",
        "body": [
            ("The problem", "Government bodies and companies keep decades of paper records. Finding one document means knowing where it was filed, and the content itself cannot be searched."),
            ("What was built", "A pipeline that extracts text from PDFs, images and Word files with Tesseract and EasyOCR (tuned for Arabic and English), cleans OCR noise, indexes every chunk with sentence-transformer embeddings in FAISS alongside full-text search, and lets users search with keywords or meaning, or chat with the archive through a local LLM."),
            ("Ahmed's role", "Technical lead: architecture, the OCR and retrieval pipeline, the FastAPI services and on-premise deployment with Docker."),
        ],
        "facts": [("Languages", "Arabic & English"), ("Search", "Hybrid: full-text + semantic"), ("Stack", "Tesseract, EasyOCR, FAISS, FastAPI"), ("LLM", "Local (GPT4All / Ollama)")],
        "shot": ("smart-archive-system", "Smart Archive System interface"), "links": [("GitHub", GH + "Smart-Arcieve-System")], "yt": "F41Q0TRTpTU",
        "ar": ("نظام الأرشفة الذكية", "قراءة المستندات العربية والإنجليزية آليًا (OCR) والبحث في الأرشيف بالكلمات أو بالمعنى، مع محادثة ذكية فوق الأرشيف."),
    },
    {
        "slug": "offline-enterprise-rag-chatbot", "vis": "chat",
        "title": "Offline Enterprise RAG Chatbot",
        "short": "Moved a government assistant from paid cloud AI to local models (Qwen 2.5, Weaviate, Whisper), answering in Arabic, English and French.",
        "tags": ["RAG", "Weaviate", "Local LLMs"],
        "answer": "Ahmed Shehta built a fully offline enterprise RAG chatbot that answers questions from an organisation's own content using a Weaviate vector database and local LLMs, so no data leaves the premises.",
        "body": [
            ("The problem", "Many public bodies cannot send internal documents to cloud AI services, yet staff and the public need fast, accurate answers from that content."),
            ("What was built", "A retrieval-augmented generation assistant that moved a government chatbot from paid cloud APIs (GPT-4, Gemini, Whisper API) to models running on the organisation's own GPU server: Qwen 2.5 14B through Ollama, sentence-transformer embeddings in Weaviate and local Whisper for voice questions. A smart scraper and Excel uploader keep the knowledge base current without duplicates."),
            ("Results", "No per-request API fees, no data sent outside, answers in Arabic, English and French in about 2 to 8 seconds, and 20 to 50 concurrent users on a single RTX 4070 Ti SUPER."),
            ("Ahmed's role", "Designed the retrieval pipeline, chose and tuned the local models and delivered the system on-premise with a one-command Docker deployment."),
        ],
        "facts": [("LLM", "Qwen 2.5 14B (local)"), ("Vector DB", "Weaviate"), ("Languages", "Arabic, English, French"), ("Cloud API cost", "None")],
        "shot": None, "links": [("GitHub", GH + "GOEIC_Chatbot_Offline")], "yt": None,
        "ar": ("مساعد مؤسسي يعمل دون إنترنت (RAG)", "نقل مساعد حكومي من خدمات السحابة المدفوعة إلى نماذج محلية على خادم الجهة: Qwen 2.5 وWeaviate وWhisper، بالعربية والإنجليزية والفرنسية."),
    },
    {
        "slug": "zilal-makkah-3d", "vis": "map",
        "title": "Zilal Makkah 3D: shaded routes for pilgrims",
        "short": "A free 3D navigation app that guides pilgrims around the Grand Mosque along shaded routes, following the sun minute by minute.",
        "tags": ["GeoAI", "3D GIS", "CesiumJS", "Live demo"],
        "answer": "Zilal Makkah 3D, built by Ahmed Shehta, is a free 3D navigation app that guides pilgrims around the Grand Mosque in Makkah along shaded, cooler walking routes instead of the shortest exposed path, recalculating as the sun moves.",
        "body": [
            ("The problem", "In summer and during Hajj, exposed asphalt and stone around the Grand Mosque can pass 50°C. Ordinary map apps send walkers along the shortest line, even when it is in full sun."),
            ("What was built", "A 3D map of the area around the Grand Mosque with 510+ hotels, landmarks and gates, 3D buildings and terrain. The app compares two routes side by side: the shortest exposed route and a shaded route through covered walkways, and shifts the shaded route through the day as tower shadows move. It runs fully in the browser on phones, with GPS and a time slider to simulate any day of the year."),
            ("Ahmed's role", "Designed and built it end to end as a free public-service project: the 3D GIS scene, the sun-position and shade logic, the pedestrian network and the mobile interface."),
        ],
        "facts": [("Data", "510+ landmarks, 3D buildings"), ("Engine", "CesiumJS"), ("Logic", "Sun azimuth & elevation"), ("Runs", "In the browser, no server")],
        "shot": ("zilal-makkah-3d", "Zilal Makkah 3D comparing the exposed route and the shaded route at noon"), "links": [("Live demo", "https://ashehta700.github.io/zilal-makkah/"), ("GitHub", GH + "zilal-makkah")], "yt": "rqvpVWMLdtA",
        "ar": ("ظلال مكة 3D", "تطبيق ملاحة ثلاثي الأبعاد مجاني يوجّه ضيوف الرحمن حول المسجد الحرام عبر المسارات المظللة، ويتابع حركة الشمس دقيقة بدقيقة."),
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
        "shot": None, "links": [], "yt": None,
        "ar": ("وكيل صوتي لطلبات السيارات (Drive-Thru)", "استقبال الطلبات بالصوت من البداية للنهاية: التعرف على الكلام وتحويل النص إلى صوت ونموذج لغوي مرتبط بنظام نقاط البيع."),
    },
    {
        "slug": "ai-video-generation", "vis": "film",
        "title": "AI video generation pipeline",
        "short": "Turns news clips into finished Arabic videos automatically: transcription, translation, voice, editing, thumbnail and upload.",
        "tags": ["LLMs", "TTS", "FastAPI", "Automation"],
        "answer": "Ahmed Shehta built an AI pipeline that produces Arabic news videos automatically: it finds clips, transcribes and translates them with LLMs, generates a voice-over, composes the video, creates the thumbnail and metadata and uploads it to YouTube on a daily schedule.",
        "body": [
            ("The problem", "Producing a daily news video takes a small team: finding footage, translating, recording a voice-over, editing and publishing."),
            ("What was built", "A FastAPI platform with a dashboard that runs the whole chain: keyword-based collection from YouTube, X, RSS or manual links, transcription, translation with OpenAI or Anthropic models, text-to-speech (Edge, ElevenLabs, PlayHT or gTTS), video composition, thumbnails, metadata and upload, with a daily scheduler and PostgreSQL job tracking."),
            ("Ahmed's role", "Designed and built the pipeline, the API and the Docker deployment."),
        ],
        "facts": [("Output", "Arabic news videos"), ("Models", "OpenAI / Anthropic + TTS"), ("Stack", "FastAPI, PostgreSQL, Docker"), ("Runs", "Daily, scheduled")],
        "shot": None, "links": [("GitHub", GH + "AI-Video-Generate")], "yt": None,
        "ar": ("منصة توليد فيديوهات بالذكاء الاصطناعي", "تحويل مقاطع الأخبار إلى فيديوهات عربية جاهزة تلقائيًا: تفريغ وترجمة وتعليق صوتي ومونتاج وصورة مصغرة ورفع."),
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
        "shot": None, "links": [], "yt": None,
        "ar": ("كشف المباني بالذكاء الاصطناعي", "نموذج YOLOv8 يستخرج المباني من صور الأقمار الصناعية والطيران ويحوّلها إلى طبقات GIS."),
    },
    {
        "slug": "nsdi-geo-portal", "vis": "map", "big": True,
        "title": "NSDI Geo Portal, Egypt",
        "short": "National Spatial Data Infrastructure portal for secure sharing of geospatial data across government.",
        "tags": ["National scale", "Django", "OGC services"],
        "answer": "Ahmed Shehta was project manager and Scrum Master for Egypt's National Spatial Data Infrastructure (NSDI) portal, which lets government bodies securely manage and share geospatial data.",
        "body": [
            ("The project", "Egypt's National Spatial Data Infrastructure connects government entities around shared, standard geospatial data for planning and monitoring urban change."),
            ("What was built", "An enterprise web portal with secure login (repeated failed attempts block the IP), four levels of role-based access, user and file management and an integrated map viewer that publishes and queries WMS, WMTS and WFS services through OpenLayers, deployed on Windows Server IIS with SQL Server."),
            ("Ahmed's role", "Project manager and Scrum Master: coordinated government entities, consultants and the software team, ran the sprints and delivered the portal and its handover. The project was covered by Egyptian national press in 2023."),
        ],
        "facts": [("Scale", "National"), ("Years", "2022 to 2023"), ("Stack", "OpenLayers, OGC services, SQL Server"), ("Role", "PM & Scrum Master")],
        "shot": ("nsdi-geo-portal", "NSDI Geo Portal"), "links": [("GitHub", GH + "Nsdi-portal")], "yt": None,
        "ar": ("بوابة البنية المعلوماتية المكانية، مصر", "مدير المشروع وScrum Master لبوابة البيانات المكانية الوطنية التي تتيح للجهات الحكومية مشاركة البيانات الجغرافية بأمان."),
    },
]

OTHER = [
    ("AI Teacher-Student Platform", "Adaptive learning for Menoufia University students: a placement test puts each student on one of 2 learning paths, every module ends with a quiz, and an AI chatbot answers questions at any step.", "ai", "Django · LLM chatbot", [("GitHub", GH + "AI-Teacher-Student")], "ai-teacher-student-platform"),
    ("Street Object Detection & GeoMapping", "Detects buildings, doors and windows in 360° street images and converts each detection to real UTM coordinates using the camera's GPS, heading and pitch, exported as GeoJSON.", "ai geo", "Computer vision · GeoPandas", [("Video", "https://www.youtube.com/watch?v=xlk15hcf8Oo"), ("GitHub", GH + "street-object-detection")], "street-object-detection"),
    ("GIS Data Downloader v5.0", "Draw an area or upload a shapefile and download 7 open data layers (Microsoft buildings, OpenStreetMap roads, buildings, waterways, parks, amenities, Natural Earth) in 3 formats. Its demo is the most watched video on my channel.", "geo tool", "Python · Streamlit", [("Video", "https://www.youtube.com/watch?v=vjLw6d8sPtA"), ("GitHub", GH + "Professional-GIS-Data-Downloader")], "gis-data-downloader"),
    ("GhostShield v2.3 Pro", "Free 230 KB privacy tool: your chats stay readable to you and show as solid black to Zoom, Meet and Teams viewers. Works with 9+ chat apps.", "tool", "Windows · Chrome extension", [("Download", "/ghostshield/"), ("GitHub", GH + "GhostShield")], "ghostshield"),
    ("Real Estate Price Prediction (Egypt)", "Scrapes apartment listings from 5 Egyptian property sites, measures distances to roads, ATMs and hospitals with PostGIS, and trains a model to predict prices.", "ai geo", "Python · ML · PostGIS", [("GitHub", GH + "Real-Estate-Price-Prediction")], None),
    ("Secure Reports Archive", "Arabic and English report library with full-text search, filters by company, type, year and author, and PDFs viewed only through signed, expiring links.", "tool", "Django · SQL Server", [("GitHub", GH + "Archieving-app")], None),
    ("Daily Tasks Survey Application", "Task and progress tracking for field surveying teams, with live GPS positions on a map.", "geo", "Django · PostgreSQL", [], "daily-tasks-survey"),
    ("PostgreSQL Auto Backup Tool", "Windows desktop app that schedules PostgreSQL backups with Windows Task Scheduler, no command line needed.", "tool", "Python · Tkinter", [("GitHub", GH + "postgresql-auto-backup-tool")], "postgresql-auto-backup"),
    ("FastAPI Backend Platform", "Production FastAPI backend for a company website (news, media, content APIs), deployed with Docker and GitHub Actions.", "tool", "FastAPI · Docker", [("GitHub", GH + "Website-backend-FastAPI")], "fastapi-backend"),
    ("Pet Clinic Mobile App", "A smart mobile app for a veterinary clinic, shown in a video demo.", "tool", "Mobile", [("Video", "https://www.youtube.com/watch?v=cgvHUnHad2A")], "yt:cgvHUnHad2A"),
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
    ("01/2024 – 12/2024", "Project Manager", "EDGE-Pro Company · New Cairo, Egypt", ["Oversaw four national projects across Egypt and Saudi Arabia (e-government, GIS).", "Led the project manager group in Egypt and coordinated remote teams in Saudi Arabia."]),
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
    ("El Watan", "30 March 2023", "https://www.elwatannews.com/news/details/6499316", "«مشروعات الرقمنة» تخفض «التعديات» إلى النصف", "الوطن", "30 مارس 2023"),
    ("Al-Dostor", "2023", "https://www.dostor.org/4344845", "جامعيون عن المنظومة المعلوماتية للتخطيط العمراني", "الدستور", "2023"),
    ("Akhbar El-Yom", "2023", "https://akhbarelyom.com/news/newdetails/4044924/1/", "الأخبار مع طلاب الأزهر بمركز البنية المعلوماتية المكانية", "أخبار اليوم", "2023"),
    ("Al-Ahram", "22 March 2023", "https://gate.ahram.org.eg/daily/NewsPrint/892553.aspx", "خطوات سريعة نحو التحول الرقمي", "الأهرام", "22 مارس 2023"),
]
FAQ = [
    ("Who is Ahmed Shehta?", "Ahmed Shehta (أحمد شحته) is an AI Engineer and PMP-certified Technical Project Lead based in Jeddah, Saudi Arabia. He builds agentic systems, Document AI, private LLM assistants and GeoAI for holding groups, enterprises and national-scale government projects in Saudi Arabia and Egypt."),
    ("What is Ahmed Shehta working on now?", "He is building an agentic ERP for a holding group, where AI agents support everyone from the board of directors to each employee across its companies."),
    ("What national projects has he worked on?", "He was project manager and Scrum Master for Egypt's National Spatial Data Infrastructure (NSDI) portal, and has led national e-government, GIS and digitisation projects in Egypt and Saudi Arabia."),
    ("Is his name spelled Shehta or Shehata?", "Shehta. His name is Ahmed Shehta (أحمد شحته). He is a different person from others named Ahmed Shehata."),
    ("What services does Ahmed Shehta offer?", "AI agents and AI-powered ERP, Document AI and smart archiving (Arabic and English OCR with natural-language search), private enterprise assistants (RAG) that can run offline, voice AI agents, GeoAI from satellite and aerial imagery, AI project delivery as a PMP-certified lead, and workshops on AI agents, LLMs and RAG."),
    ("What projects has he built?", "18+ AI and GIS projects, including an agentic ERP for a holding group, a Smart Archive System (OCR, LLMs and semantic search), an offline enterprise RAG chatbot, Zilal Makkah 3D shaded walking routes for pilgrims, a drive-thru voice AI agent, an AI video generation pipeline, AI building detection with YOLOv8 and Egypt's National Spatial Data Infrastructure portal."),
    ("Does he build Arabic AI?", "Yes. He builds Arabic-first AI: Arabic and English OCR for archives, Arabic LLM assistants that can run privately on-premise, and Arabic voice agents."),
    ("Can his AI solutions run privately or offline?", "Yes. He builds private enterprise assistants that run on the organisation's own servers, even fully offline, so documents never leave the organisation."),
    ("What certifications and education does he have?", "He is PMP certified and holds a Machine Learning and AI diploma (AMIT), Oracle Cloud Infrastructure Associate, the ITI Open Source Full Stack Python diploma and Esri GIS certificates, among 20+ certificates. He has a Bachelor of Computer Science from Zagazig University and is pursuing a Master's degree in GeoAI there."),
    ("What is GhostShield?", "GhostShield is Ahmed Shehta's free privacy tool for Windows. Chats such as WhatsApp Web, Slack and Telegram stay readable on your screen but show as solid black to viewers in Zoom, Google Meet and Teams screen shares."),
    ("How can I work with Ahmed Shehta?", "Book a 30-minute call on Calendly, send a message through the contact form on ahmedshehta.online, or reach him on WhatsApp or LinkedIn. He works with teams in Saudi Arabia, the GCC and Egypt."),
]

NAV = [("Work", "/projects/"), ("Services", "/services/"), ("About", "/about/"), ("Press", "/press/"), ("GhostShield", "/ghostshield/")]
NAV_AR = [("الأعمال", "/ar/#work"), ("الخدمات", "/ar/#services"), ("المسيرة", "/ar/#journey"), ("في الإعلام", "/ar/#press"), ("GhostShield", "/ar/ghostshield/")]


# ---------------------------------------------------------------- layout
def ld(graph):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")) + "</script>"


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}


def snippet(text, limit=158):
    """Search-result length: whole sentences up to the limit, else cut at a word."""
    if len(text) <= limit:
        return text
    out = ""
    for sent in re.split(r"(?<=[.!?؟])\s+", text):
        if len(out) + len(sent) + 1 > limit:
            break
        out = (out + " " + sent).strip()
    if len(out) >= 80:
        return out
    cut = text[:limit - 1].rsplit(" ", 1)[0].rstrip(",;:·–-")
    return cut + "…"


def head(path, title, desc, graph, lang="en", alt=None, og_type="website", image=OG):
    url = SITE + path
    desc = snippet(desc)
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
<meta name="theme-color" content="#fcfcfa">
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=IBM+Plex+Sans+Arabic:wght@400;500;600&display=swap">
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
    cta = "احجز موعدًا" if lang == "ar" else "Book a call"
    home = "/ar/" if lang == "ar" else "/"
    return f'''<a class="skip" href="#main">{'تخطي للمحتوى' if lang == 'ar' else 'Skip to content'}</a>
<header><div class="nav">
 <a class="brand" href="{home}"><img class="lg" src="/assets/img/logo-dark.png" alt="" width="31" height="34">{'أحمد شحته' if lang == 'ar' else 'Ahmed Shehta'}</a>
 <nav aria-label="Main">{links}</nav>
 {other}
 <a class="btn p" href="{CALENDLY}" target="_blank" rel="noopener">{cta}</a>
</div></header>
<main id="main">
'''


def footer(lang="en"):
    ar = lang == "ar"
    return f'''</main>
<footer><span style="display:flex;gap:10px;align-items:center"><img src="/assets/img/logo-dark.png" alt="" width="22" height="24">© 2026 Ahmed Shehta · أحمد شحته</span>
<span class="ficons">{social_icons()}<a href="{CV}">{'السيرة الذاتية' if ar else 'CV (PDF)'}</a></span>
<span class="coord">{'جدة، المملكة العربية السعودية' if ar else 'Jeddah, Saudi Arabia'}</span></footer>
<button class="chatfab" type="button" data-chat aria-label="{'محادثة مباشرة مع أحمد' if ar else 'Live chat with Ahmed'}"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M4 5h16v11H9l-5 4z"/><circle cx="9" cy="10.5" r="1" fill="currentColor"/><circle cx="12" cy="10.5" r="1" fill="currentColor"/><circle cx="15" cy="10.5" r="1" fill="currentColor"/></svg><span>{'تحدّث معي' if ar else 'Chat with me'}</span></button>
<script src="/assets/site.js?v={ASSET_V}" defer></script>
</body>
</html>
'''


def contact(lang="en"):
    ar = lang == "ar"
    t = (lambda en, a: a if ar else en)
    return f'''<section class="band contact" id="contact">
 <div class="w cgrid">
  <div><h2>{t("Have a project that needs AI to actually ship?", "لديك مشروع يحتاج ذكاءً اصطناعيًا يعمل فعلًا؟")}</h2>
   <p class="lead">{t("Book a 30-minute call, send a message, or reach me on WhatsApp.", "احجز مكالمة لمدة 30 دقيقة، أو أرسل رسالة، أو تواصل عبر واتساب.")}</p>
   <div class="cta" style="margin-bottom:0"><a class="btn p" href="{CALENDLY}" target="_blank" rel="noopener">{t("Book a 30-min call", "احجز مكالمة (30 دقيقة)")}</a><a class="btn" href="{WHATSAPP}" target="_blank" rel="noopener">{icon("whatsapp", 18)}{t("WhatsApp", "واتساب")}</a><button class="btn" type="button" data-chat>{t("Live chat", "محادثة مباشرة")}</button><a class="btn" href="{CV}">{t("Download CV", "السيرة الذاتية")}</a></div>
   <div class="cways">{social_icons()}</div>
  </div>
  <form class="cform" id="cf" aria-label="{t('Contact form', 'نموذج التواصل')}" novalidate>
   <input id="cn" name="name" autocomplete="name" placeholder="{t('Your name', 'الاسم')}" aria-label="{t('Your name', 'الاسم')}">
   <input id="ce" name="email" type="email" autocomplete="email" placeholder="{t('Your email', 'البريد الإلكتروني')}" aria-label="{t('Your email', 'البريد الإلكتروني')}">
   <input id="cp" name="phone" type="tel" autocomplete="tel" placeholder="{t('Phone (optional)', 'رقم الجوال (اختياري)')}" aria-label="{t('Phone (optional)', 'رقم الجوال (اختياري)')}">
   <input id="cj" name="subject" placeholder="{t('Subject', 'الموضوع')}" aria-label="{t('Subject', 'الموضوع')}">
   <textarea id="cm" name="message" placeholder="{t('What are you working on?', 'حدّثنا عن مشروعك')}" aria-label="{t('Message', 'الرسالة')}"></textarea>
   <button class="btn p" type="submit">{t('Send message', 'إرسال')}</button><small id="cs" role="status" style="min-height:1.2em"></small>
  </form>
 </div>
</section>
'''


def case_card(c, ar=False):
    tr = {"In progress": "قيد التنفيذ", "Live demo": "تجربة مباشرة", "National scale": "مشروع وطني", "AI agents": "وكلاء AI", "Semantic search": "بحث دلالي", "Local LLMs": "نماذج محلية", "Automation": "أتمتة", "OGC services": "خدمات OGC", "LLM orchestration": "تنسيق النماذج اللغوية"}
    tags = "".join(f"<span>{e(tr.get(t, t) if ar else t)}</span>" for t in c["tags"])
    vis = f'<div class="vis"><img src="/assets/img/projects/{c["shot"][0]}.webp" alt="" loading="lazy"></div>' if c["shot"] and c["slug"] != "nsdi-geo-portal" else f'<div class="vis" data-vis="{c["vis"]}" aria-hidden="true"></div>'
    title, short = (c["ar"] if ar else (c["title"], c["short"]))
    more = []
    if c["yt"]:
        more.append("فيديو" if ar else "Video")
    if any(n == "Live demo" for n, _ in c["links"]):
        more.append("تجربة مباشرة" if ar else "Live demo")
    if any(n == "GitHub" for n, _ in c["links"]):
        more.append("GitHub")
    extra = " · ".join(more)
    go = "دراسة الحالة (بالإنجليزية) ←" if ar else "Case study →"
    lang = ' hreflang="en"' if ar else ""
    return f'''<article class="case{' big' if c.get('big') else ''}">{vis}<div><h3><a href="/projects/{c['slug']}/"{lang}>{e(title)}</a></h3><p class="mut" style="margin-bottom:12px">{e(short)}</p><div class="tags">{tags}</div></div><div class="res"><span>{extra}</span><b>{go}</b></div></article>'''


def link_btns(links):
    return "".join(f'<a href="{u}"{" target=\"_blank\" rel=\"noopener\"" if u.startswith("http") else ""}>{e(n)}</a>' for n, u in links)


ONE_LINE = {
    "AI Teacher-Student Platform": "Adaptive learning paths with an AI tutor.",
    "Street Object Detection & GeoMapping": "Doors, windows and buildings from 360° photos onto the map.",
    "GIS Data Downloader v5.0": "7 open GIS layers for any area, in one click.",
    "GhostShield v2.3 Pro": "Hides your chats from screen shares. Free.",
    "Real Estate Price Prediction (Egypt)": "Apartment prices predicted from 5 listing sites.",
    "Secure Reports Archive": "Bilingual report library with signed, expiring links.",
    "Daily Tasks Survey Application": "Field survey tasks with live GPS on a map.",
    "PostgreSQL Auto Backup Tool": "Scheduled PostgreSQL backups, no command line.",
    "FastAPI Backend Platform": "Company website backend, Docker and CI/CD.",
    "Pet Clinic Mobile App": "Mobile app for a veterinary clinic.",
}


def other_list(compact=False):
    rows = []
    for n, d, c, t, l, img in OTHER:
        if compact:
            short = ONE_LINE.get(n, d.split(". ")[0].rstrip(".") + ".")
            go = l[0][1] if l else "/projects/"
            ext = ' target="_blank" rel="noopener"' if go.startswith("http") else ""
            rows.append(f'<li data-c="{c}"><a href="{go}"{ext}><b>{e(n)}</b><span>{e(short)}</span><small>{e(t)}</small></a></li>')
            continue
        if img and img.startswith("yt:"):
            th = f'<img src="https://i.ytimg.com/vi/{img[3:]}/mqdefault.jpg" alt="" loading="lazy" width="320" height="180">'
        elif img:
            th = f'<img src="/assets/img/projects/{img}.webp" alt="" loading="lazy">'
        else:
            th = f'<span class="ph-ic" aria-hidden="true">{e(t.split(" · ")[0])}</span>'
        links = f'<div class="lk">{link_btns(l)}</div>' if l else ""
        rows.append(f'<li data-c="{c}"><div class="th">{th}</div><div class="bd"><b>{e(n)}</b><p>{e(d)}</p><small>{e(t)}</small>{links}</div></li>')
    return "".join(rows)


FILTERS = '<div class="filt" id="filt" role="group" aria-label="Filter projects"><button aria-pressed="true" data-f="all">All</button><button aria-pressed="false" data-f="ai">AI</button><button aria-pressed="false" data-f="geo">GIS &amp; GeoAI</button><button aria-pressed="false" data-f="tool">Tools</button></div>'


def write(path, content):
    out = os.path.join(ROOT, path.lstrip("/"))
    if out.endswith("/"):
        out = out + "index.html"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(content)


def stats(ar=False):
    n = len(CASES) + len(OTHER)
    items = [(f"{n}+", "مشروع ذكاء اصطناعي وGIS" if ar else "AI & GIS projects built"), ("35+", "مستودع على GitHub" if ar else "repositories on GitHub"), ("PMP", "مدير مشاريع معتمد" if ar else "certified project lead"), ("20+", "شهادة ودبلومة" if ar else "certificates")]
    return '<div class="stats">' + "".join(f"<div><b>{a}</b>{b}</div>" for a, b in items) + "</div>"


def press_block(ar=False):
    t = (lambda en, a: a if ar else en)
    heads = "".join(f'''<a class="qcard" href="{u}" target="_blank" rel="noopener"><span class="qm" aria-hidden="true">“</span><q lang="ar" dir="rtl">{e(h)}</q><span class="src"><b>{e(n_ar if ar else n)}</b> · {e(d_ar if ar else d)} · {t("headline", "عنوان الخبر")}</span></a>''' for n, d, u, h, n_ar, d_ar in PRESS if n != "Al-Dostor")
    return f'''<section class="band" id="press"><div class="w">
 <h2>{t("In the press", "في الإعلام")}</h2>
 <p class="mut">{t("Egyptian national press, 2023: university students visiting the National Spatial Data Infrastructure centre, where Ahmed was the project manager.", "الصحافة المصرية، 2023: زيارات طلاب الجامعات لمركز البنية المعلوماتية المكانية، حيث كان أحمد مديرًا للمشروع.")}</p>
 <div class="qhero">
  <figure><picture><source srcset="/assets/img/press-nsdi-students-briefing.webp" type="image/webp"><img src="/assets/img/press-nsdi-students-briefing.jpg" alt="{t('Ahmed Shehta briefing university students at the national spatial data infrastructure centre', 'أحمد شحته يشرح منظومة البيانات المكانية لطلاب الجامعات')}" width="779" height="440" loading="lazy"></picture></figure>
  <blockquote dir="rtl" lang="ar"><span class="qm" aria-hidden="true">“</span>المشروع يستهدف ترشيد أوجه الإنفاق الحكومي<cite>المهندس أحمد شحتة، مدير المشروع · <a href="https://www.dostor.org/4344845" target="_blank" rel="noopener">الدستور، 2023</a></cite></blockquote>
 </div>
 <div class="qgrid">
  {heads}
  <figure class="qphoto"><picture><source srcset="/assets/img/press-nsdi-operations-centre.webp" type="image/webp"><img src="/assets/img/press-nsdi-operations-centre.jpg" alt="{t('Ahmed Shehta at the spatial data infrastructure operations centre', 'أحمد شحته في مركز عمليات البنية المعلوماتية المكانية')}" width="600" height="400" loading="lazy"></picture><figcaption>{t("At the NSDI operations centre, 2023", "في مركز عمليات البنية المعلوماتية المكانية، 2023")}</figcaption></figure>
 </div>
 <div class="refs"><a class="btn" href="/press/">{t("Press kit", "الملف الصحفي (بالإنجليزية)")}</a><a class="btn" href="{WIKIDATA}" target="_blank" rel="me noopener">{icon("wikidata", 17)}{t("Wikidata profile", "الملف على ويكي بيانات")}</a><a class="btn" href="{YOUTUBE}" target="_blank" rel="me noopener">{icon("youtube", 17)}{t("YouTube demos", "فيديوهات المشاريع")}</a></div>
</div></section>
'''


# ---------------------------------------------------------------- pages
def home():
    desc = "Ahmed Shehta (أحمد شحته) is an AI Engineer and PMP-certified Technical Project Lead in Jeddah building AI agents, agentic ERP, Document AI and GeoAI."
    title = "Ahmed Shehta – AI Engineer & Technical Project Lead (PMP)"
    graph = [PERSON, WEBSITE,
             {"@type": "ProfilePage", "@id": SITE + "/#profilepage", "url": SITE + "/", "name": title, "inLanguage": "en", "dateModified": TODAY, "mainEntity": {"@id": PERSON_ID}},
             {"@type": "FAQPage", "@id": SITE + "/#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
    svc = "".join(f'<div><span class="n" data-ic="{i}"></span><h3>{e(n)}</h3><p>{e(d)}</p></div>' for i, n, d, _ in SERVICES[:6])
    certs = "".join(f"<div><i>{a}</i><b>{e(b)}</b><small>{e(c)}</small></div>" for a, b, c in TOPCERTS)
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    body = head("/", title, desc, graph, alt=[("en", "/"), ("ar", "/ar/")], og_type="profile") + header("/") + f'''
<section class="hero" id="top">
 <svg id="topo" aria-hidden="true"></svg>
 <div class="band w hgrid">
  <div>
   <div class="kick"><b></b>Now building an agentic ERP · open to AI projects</div>
   <h1>I build AI that <mark>runs real organisations.</mark></h1>
   <p class="lead"><strong>Ahmed Shehta</strong> is an AI Engineer and PMP-certified Technical Project Lead building agentic systems, Document AI and GeoAI for holding groups, enterprises and national-scale government projects. From the boardroom to the last employee.</p>
   <div class="cta"><a class="btn p" href="{CALENDLY}" target="_blank" rel="noopener">Book a 30-min call</a><a class="btn" href="/projects/">See the work</a><button class="btn" type="button" data-chat>Chat with me</button></div>
   {stats()}
   <ul class="focus" aria-label="Focus areas">{"".join(f"<li>{x}</li>" for x in ["Agentic ERP", "AI agents", "Document AI", "Arabic LLMs", "Private RAG", "Voice agents", "GeoAI", "AI delivery (PMP)"])}</ul>
  </div>
  <div class="card">
   <span class="hlogo" aria-hidden="true"><img src="/assets/img/logo-mark.webp" alt="" width="221" height="240"></span>
   <div class="ph"><picture><source srcset="/assets/img/ahmed-shehta-portrait.webp" type="image/webp"><img src="{PHOTO}" alt="Ahmed Shehta, AI Engineer and Technical Project Lead" width="620" height="826" fetchpriority="high"></picture><span class="pin">Jeddah, Saudi Arabia</span></div>
   <div class="meta">
    <div class="nm">Ahmed Shehta</div><div class="ar" lang="ar">أحمد شحته</div>
    <div class="rl">AI Engineer · Technical Project Lead (PMP) · GeoAI</div>
    <div class="bar" aria-hidden="true"></div>
   </div>
  </div>
 </div>
</section>


<section class="band" id="work"><div class="w">
 <h2>Selected work</h2>
 <p class="mut">AI systems built for real organisations, from a holding group's operations to national spatial data. Each one has a case study, and many have a video, live demo or code.</p>
 <div class="wgrid">{"".join(case_card(c) for c in CASES)}</div>
</div></section>

<section class="band" id="all" style="padding-top:0"><div class="w">
 <div class="ahead"><h2>More projects</h2>{FILTERS}</div>
 <ul class="plist mini" id="plist">{other_list(True)}</ul>
 <div class="cta" style="margin-top:22px;margin-bottom:0"><a class="btn" href="/projects/">All projects with details</a></div>
</div></section>

<section class="band svc" id="services"><div class="w">
 <h2>How I can help</h2>
 <p class="mut">For government entities, enterprises and holding groups who need AI delivered, not just prototyped.</p>
 <div class="sgrid">{svc}</div>
 <div class="cta" style="margin-bottom:0"><a class="btn p" href="/services/">All services</a><a class="btn" href="{CALENDLY}" target="_blank" rel="noopener">Book a call</a></div>
</div></section>

<section class="band" id="journey"><div class="w">
 <h2>The route so far</h2>
 <p class="mut">From hospital systems in Cairo to national platforms and agentic AI in Saudi Arabia.</p>
 <div class="route"><ol>
  <li><div class="yr">2017</div><h3>Air Force General Hospital</h3><p>Systems Branch Officer, Cairo</p></li>
  <li><div class="yr">2022</div><h3>EDGE-Pro · NSDI</h3><p>PM &amp; Scrum Master for Egypt's National Spatial Data Infrastructure</p></li>
  <li><div class="yr">2024</div><h3>AI diploma · Project Manager</h3><p>Four national projects across Egypt and KSA</p></li>
  <li><div class="yr">2025</div><h3>Alqotr · Riyadh</h3><p>Project Manager, national GIS and digitisation</p></li>
  <li class="now"><div class="yr">Now</div><h3>Jeddah · AI lead</h3><p>Agentic ERP, AI archiving, Zilal Makkah 3D. Master's in GeoAI.</p></li>
 </ol></div>
 <p style="margin-top:24px"><a class="btn" href="/about/">Full experience</a></p>
</div></section>

<section class="band" id="certificates" style="background:var(--paper)"><div class="w">
 <h2>Certificates</h2>
 <p class="mut">20+ certificates, diplomas and awards. The ones that matter most first.</p>
 <div class="cgr">{certs}</div>
 <p style="margin-top:20px"><a class="btn" href="/about/#certificates">See all certificates</a></p>
</div></section>

''' + press_block() + f'''
<section class="band faq" id="faq" style="background:var(--paper)"><div class="w" style="max-width:900px">
 <h2>Questions people ask</h2>
 {faq}
</div></section>
''' + contact() + footer()
    write("/", body)


def arabic():
    desc = "أحمد شحته مهندس ذكاء اصطناعي وقائد مشاريع تقنية معتمد PMP في جدة، يبني وكلاء الذكاء الاصطناعي وأنظمة ERP الذكية والأرشفة الذكية وحلول GeoAI."
    title = "أحمد شحته – مهندس ذكاء اصطناعي وقائد مشاريع تقنية (PMP)"
    faq_ar = [("من هو أحمد شحته؟", "أحمد شحته مهندس ذكاء اصطناعي وقائد مشاريع تقنية معتمد PMP، مقيم في جدة بالمملكة العربية السعودية. يبني وكلاء الذكاء الاصطناعي وحلول الأرشفة الذكية والمساعدات المؤسسية الخاصة وGeoAI للمجموعات القابضة والشركات والمشاريع الحكومية في السعودية ومصر."),
              ("على ماذا يعمل حاليًا؟", "يبني نظام ERP بوكلاء ذكاء اصطناعي لمجموعة قابضة، يخدم الجميع من مجلس الإدارة إلى كل موظف في شركات المجموعة."),
              ("ما المشاريع الوطنية التي عمل عليها؟", "كان مدير مشروع وScrum Master لبوابة البنية المعلوماتية المكانية الوطنية في مصر، وقاد مشاريع حكومة إلكترونية ونظم معلومات جغرافية ورقمنة في مصر والسعودية."),
              ("ما الخدمات التي يقدمها؟", "وكلاء ذكاء اصطناعي وأنظمة ERP ذكية، وأرشفة ذكية للمستندات بالعربية والإنجليزية مع بحث باللغة الطبيعية، ومساعدات مؤسسية خاصة يمكن تشغيلها دون اتصال بالإنترنت، ووكلاء صوتيون، وتحليل صور الأقمار الصناعية بالذكاء الاصطناعي، وإدارة مشاريع الذكاء الاصطناعي، وورش عمل تدريبية."),
              ("ما أبرز المشاريع التي نفذها؟", "أكثر من 18 مشروعًا في الذكاء الاصطناعي ونظم المعلومات الجغرافية، منها نظام ERP بوكلاء ذكاء اصطناعي لمجموعة قابضة، ونظام الأرشفة الذكية، ومساعد مؤسسي يعمل دون إنترنت، وظلال مكة ثلاثي الأبعاد لمسارات المشي المظللة للحجاج، ووكيل صوتي لطلبات الدرايف ثرو، وبوابة البنية المعلوماتية المكانية الوطنية في مصر."),
              ("هل يبني حلول ذكاء اصطناعي باللغة العربية؟", "نعم، يبني حلولًا عربية أولًا: قراءة المستندات العربية والإنجليزية، ومساعدات ذكية بالعربية تعمل داخل المؤسسة، ووكلاء صوتيين بالعربية."),
              ("هل يمكن تشغيل الحلول بشكل خاص دون إنترنت؟", "نعم، يبني مساعدات مؤسسية تعمل على خوادم المؤسسة نفسها، وحتى دون اتصال بالإنترنت، فلا تغادر المستندات المؤسسة."),
              ("ما شهاداته ومؤهلاته؟", "حاصل على شهادة PMP، ودبلومة تعلم الآلة والذكاء الاصطناعي من AMIT، وشهادة Oracle Cloud Infrastructure Associate، ودبلومة ITI في تطوير Python، وشهادات Esri، ضمن أكثر من 20 شهادة. حاصل على بكالوريوس علوم الحاسب من جامعة الزقازيق، ويدرس الماجستير في GeoAI بها."),
              ("كيف يُكتب اسمه بالإنجليزية؟", "Ahmed Shehta، وليس Shehata."),
              ("كيف أتواصل معه؟", "احجز مكالمة لمدة 30 دقيقة عبر Calendly، أو أرسل رسالة من النموذج أسفل الصفحة، أو تواصل عبر واتساب أو LinkedIn.")]
    graph = [PERSON, WEBSITE, {"@type": "ProfilePage", "@id": SITE + "/ar/#profilepage", "url": SITE + "/ar/", "name": title, "inLanguage": "ar", "dateModified": TODAY, "mainEntity": {"@id": PERSON_ID}},
             {"@type": "FAQPage", "@id": SITE + "/ar/#faq", "inLanguage": "ar", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_ar]}]
    svc_ar = [("flow", "وكلاء الذكاء الاصطناعي وأنظمة ERP الذكية", "وكلاء ينجزون الموافقات والتقارير والعمل اليومي داخل الشركة، ويبقى القرار بيد الإنسان."),
              ("doc", "الذكاء الاصطناعي للمستندات والأرشفة", "قراءة المستندات العربية والإنجليزية آليًا (OCR) والبحث في الأرشيف بلغة طبيعية."),
              ("chat", "مساعد مؤسسي خاص (RAG)", "مساعد ذكي على بيانات الجهة نفسها، يعمل دون إنترنت عندما تتطلب السياسات ذلك."),
              ("mic", "الوكلاء الصوتيون", "التعرف على الكلام وتحويل النص إلى صوت مع نموذج لغوي، مرتبطة بأنظمة البيع وخدمة العملاء."),
              ("map", "GeoAI", "استخراج المباني والتعديات والمعالم العمرانية من صور الأقمار الصناعية والطيران."),
              ("flag", "إدارة مشاريع الذكاء الاصطناعي (PMP)", "من تحديد النطاق والتخطيط حتى التسليم، للجهات الحكومية والشركات.")]
    svc = "".join(f'<div><span class="n" data-ic="{i}"></span><h3>{n}</h3><p>{d}</p></div>' for i, n, d in svc_ar)
    certs = "".join(f"<div><i>{a}</i><b>{e(b)}</b><small>{e(c)}</small></div>" for a, b, c in TOPCERTS)
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq_ar)
    body = head("/ar/", title, desc, graph, lang="ar", alt=[("en", "/"), ("ar", "/ar/")], og_type="profile") + header("/ar/", "ar") + f'''
<section class="hero" id="top">
 <svg id="topo" aria-hidden="true"></svg>
 <div class="band w hgrid">
  <div>
   <div class="kick"><b></b>أعمل حاليًا على نظام ERP بوكلاء ذكاء اصطناعي · متاح لمشاريع AI</div>
   <h1>أبني ذكاءً اصطناعيًا <mark>يُشغّل مؤسسات حقيقية.</mark></h1>
   <p class="lead"><strong>أحمد شحته</strong> مهندس ذكاء اصطناعي وقائد مشاريع تقنية معتمد PMP، يبني وكلاء الذكاء الاصطناعي وأنظمة الأرشفة الذكية وحلول GeoAI للمجموعات القابضة والشركات والمشاريع الحكومية الكبرى. من مجلس الإدارة إلى آخر موظف.</p>
   <div class="cta"><a class="btn p" href="{CALENDLY}" target="_blank" rel="noopener">احجز مكالمة (30 دقيقة)</a><a class="btn" href="#work">شاهد الأعمال</a><a class="btn" href="#contact">تواصل معي</a></div>
   {stats(True)}
   <ul class="focus" aria-label="مجالات التركيز">{"".join(f"<li>{x}</li>" for x in ["ERP بوكلاء ذكاء اصطناعي", "وكلاء AI", "الذكاء الاصطناعي للمستندات", "نماذج لغوية عربية", "RAG خاص", "وكلاء صوتيون", "GeoAI", "إدارة مشاريع (PMP)"])}</ul>
  </div>
  <div class="card">
   <span class="hlogo" aria-hidden="true"><img src="/assets/img/logo-mark.webp" alt="" width="221" height="240"></span>
   <div class="ph"><picture><source srcset="/assets/img/ahmed-shehta-portrait.webp" type="image/webp"><img src="{PHOTO}" alt="أحمد شحته، مهندس ذكاء اصطناعي وقائد مشاريع تقنية" width="620" height="826" fetchpriority="high"></picture><span class="pin">جدة، السعودية</span></div>
   <div class="meta"><div class="nm">أحمد شحته</div><div class="ar" lang="en" dir="ltr" style="direction:ltr;text-align:left">Ahmed Shehta</div><div class="rl">مهندس ذكاء اصطناعي · قائد مشاريع تقنية (PMP) · GeoAI</div><div class="bar" aria-hidden="true"></div></div>
  </div>
 </div>
</section>


<section class="band" id="work"><div class="w">
 <h2>أبرز الأعمال</h2>
 <p class="mut">أنظمة ذكاء اصطناعي لمؤسسات حقيقية، من عمليات مجموعة قابضة إلى البيانات المكانية الوطنية. لكل مشروع دراسة حالة مفصلة بالإنجليزية.</p>
 <div class="wgrid">{"".join(case_card(c, ar=True) for c in CASES)}</div>
 <p style="margin-top:24px"><a class="btn" href="/projects/" hreflang="en">كل المشاريع ({len(CASES) + len(OTHER)})</a></p>
</div></section>

<section class="band svc" id="services"><div class="w">
 <h2>كيف أساعدك</h2>
 <p class="mut">للجهات الحكومية والشركات والمجموعات القابضة التي تحتاج ذكاءً اصطناعيًا يُنفَّذ فعلًا، لا مجرد نموذج تجريبي.</p>
 <div class="sgrid">{svc}</div>
</div></section>

<section class="band" id="journey"><div class="w">
 <h2>المسيرة</h2>
 <p class="mut">من أنظمة المستشفيات في القاهرة إلى المنصات الوطنية والذكاء الاصطناعي في السعودية.</p>
 <div class="route"><ol>
  <li><div class="yr">2017</div><h3>مستشفى القوات الجوية</h3><p>ضابط فرع النظم، القاهرة</p></li>
  <li><div class="yr">2022</div><h3>EDGE-Pro · البنية المعلوماتية المكانية</h3><p>مدير مشروع وScrum Master للبنية المعلوماتية المكانية الوطنية في مصر</p></li>
  <li><div class="yr">2024</div><h3>دبلومة AI · مدير مشاريع</h3><p>أربعة مشاريع وطنية في مصر والسعودية</p></li>
  <li><div class="yr">2025</div><h3>شركة القطر · الرياض</h3><p>مدير مشروع للرقمنة ونظم المعلومات الجغرافية</p></li>
  <li class="now"><div class="yr">الآن</div><h3>جدة · قائد تقني للذكاء الاصطناعي</h3><p>ERP بوكلاء ذكاء اصطناعي، أرشفة ذكية، ظلال مكة 3D. ماجستير في GeoAI.</p></li>
 </ol></div>
</div></section>

<section class="band" id="certificates" style="background:var(--paper)"><div class="w">
 <h2>الشهادات</h2>
 <p class="mut">أكثر من 20 شهادة ودبلومة وتقدير، وهذه أهمها.</p>
 <div class="cgr" dir="ltr" style="text-align:left">{certs}</div>
 <p style="margin-top:20px"><a class="btn" href="/about/#certificates" hreflang="en">كل الشهادات</a></p>
</div></section>
''' + press_block(True) + f'''
<section class="band faq" id="faq" style="background:var(--paper)"><div class="w" style="max-width:900px">
 <h2>أسئلة شائعة</h2>
 {faq}
</div></section>
''' + contact("ar") + footer("ar")
    write("/ar/", body)


def services():
    title = "AI services – Ahmed Shehta, AI Engineer (PMP)"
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
    title = "AI & GIS projects – Ahmed Shehta, AI Engineer"
    desc = "AI and GIS projects by Ahmed Shehta: agentic ERP, smart archiving with OCR and LLMs, offline RAG chatbot, drive-thru voice agent, AI building detection and Egypt's NSDI geo portal."
    graph = [PERSON, WEBSITE, crumbs_ld([("Home", "/"), ("Projects", "/projects/")]),
             {"@type": "ItemList", "name": "Projects by Ahmed Shehta", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/projects/{c['slug']}/", "name": c["title"]} for i, c in enumerate(CASES)]}]
    body = head("/projects/", title, desc, graph) + header("/projects/") + f'''
<section class="band phead"><div class="w">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / Projects</nav>
 <h1>Projects</h1>
 <p class="lead">Case studies of AI systems Ahmed Shehta has built and led, followed by smaller tools and GIS projects. Where the code is public it links to GitHub, and many projects have a video on <a href="{YOUTUBE}" rel="me noopener">YouTube</a>.</p>
 <div class="stats" style="margin-top:22px"><div><b>{len(CASES) + len(OTHER)}</b>projects on this page</div><div><b>{len(CASES)}</b>detailed case studies</div><div><b>6</b>video demos</div><div><b>35+</b>repositories on GitHub</div></div>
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
    if c["yt"]:
        shot += f'<button class="yt" type="button" data-yt="{c["yt"]}" aria-label="Play video: {e(c["title"])}"><img src="https://i.ytimg.com/vi/{c["yt"]}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360"><span>Watch the demo</span></button>'
    links = c["links"] + ([("YouTube", f"https://www.youtube.com/watch?v={c['yt']}")] if c["yt"] else [])
    linkrow = '<div class="links">' + "".join(f'<a class="btn" href="{u}" rel="noopener">{e(n)}</a>' for n, u in links) + "</div>" if links else ""
    nxt = CASES[(i + 1) % len(CASES)]
    body = head(path, title, desc, graph, og_type="article") + header("/projects/") + f'''
<section class="band phead"><div class="w">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/projects/">Projects</a> / {e(c['title'])}</nav>
 <h1>{e(c['title'])}</h1>
 <p class="lead">{e(c['answer'])}</p>
 <div class="tags">{"".join(f"<span>{e(t)}</span>" for t in c['tags'])}</div>
 {linkrow}
</div></section>
<section class="band"><div class="w prose">
 <dl class="facts">{facts}</dl>
 {shot}
 {sections}
 <p style="margin-top:2em"><a class="btn p" href="{CALENDLY}" target="_blank" rel="noopener">Talk about a similar project</a> <a class="btn" href="/projects/{nxt['slug']}/">Next: {e(nxt['title'])}</a></p>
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
 <div class="abgrid"><div>
 <h1>About Ahmed Shehta</h1>
 <p class="lead">Ahmed Shehta (أحمد شحته) is an AI Engineer and PMP-certified Technical Project Lead based in Jeddah, Saudi Arabia. He has built {len(CASES) + len(OTHER)}+ AI and GIS projects across documents, language, speech, vision and maps, and has spent 10+ years delivering national-scale projects in Egypt and Saudi Arabia. Today he is building an agentic ERP that brings AI agents to every level of a holding group.</p>
 <div class="cta"><a class="btn p" href="{CV}">Download CV (PDF)</a><a class="btn" href="/#contact">Contact</a></div>
 </div>
 <div class="talk" aria-label="Ahmed's logo introducing him">
  <div class="bubble" aria-live="off"><span id="say">Hi, I'm Ahmed's logo. Let me tell you about him.</span><i class="caret"></i></div>
  <div class="l3d" id="l3d">{''.join(f'<img src="/assets/img/logo-mark.webp" alt="" width="221" height="240" style="--z:{k}">' for k in range(8))}<span class="shadow"></span></div>
  <script type="application/json" id="lines">{json.dumps(["Hi, I'm Ahmed's logo. Let me tell you about him.", "He has built " + str(len(CASES) + len(OTHER)) + "+ AI and GIS projects.", "Right now he's building an agentic ERP: AI agents for every employee of a holding group.", "He digitised archives with Arabic OCR and private LLMs.", "He led Egypt's National Spatial Data Infrastructure portal.", "PMP certified. He ships on time.", "Want to work with him? Book a 30-minute call."])}</script>
 </div>
 </div>
</div></section>
<section class="band"><div class="w"><h2>Experience</h2><div class="xp">{xp}</div></div></section>
<section class="band" style="padding-top:0"><div class="w"><h2>Education</h2><div class="xp">{edu}</div></div></section>
<section class="band" id="certificates" style="background:var(--paper)"><div class="w"><h2>Certificates and awards</h2><p class="mut">Tap a certificate to open it.</p><div class="certimgs" id="certimgs">{certs}</div><button class="btn morebtn" type="button" data-more="certimgs">Show all certificates</button></div></section>
<section class="band"><div class="w"><h2>Skills</h2><p class="lead" style="max-width:none">AI agents and LLM orchestration · RAG and vector databases (Weaviate, pgvector, FAISS) · OCR and Document AI · speech (ASR/TTS) · computer vision (YOLOv8) · GeoAI and GIS (ArcGIS Pro, QGIS, PostGIS) · Python, FastAPI, Django · Docker, Kubernetes, CI/CD · Agile, Scrum and PMP project delivery · Arabic and English.</p></div></section>
''' + footer()
    write("/about/", body)


def press_page():
    title = "Press & media – Ahmed Shehta, AI Engineer"
    desc = "Press kit for Ahmed Shehta (أحمد شحته): official photos, short and long bios in English and Arabic, name spelling, press coverage and contact."
    graph = [PERSON, WEBSITE, crumbs_ld([("Home", "/"), ("Press", "/press/")])]
    short_en = "Ahmed Shehta is an AI Engineer and PMP-certified Technical Project Lead based in Jeddah, Saudi Arabia. He builds agentic systems, Document AI and GeoAI for holding groups, enterprises and national government projects in Saudi Arabia and Egypt."
    long_en = short_en + " He was project manager and Scrum Master for Egypt's National Spatial Data Infrastructure portal, has led national e-government and GIS projects across Egypt and Saudi Arabia, and is currently building an agentic ERP that brings AI agents to every level of a holding group. He holds the PMP certification and a Machine Learning and AI diploma, and is pursuing a Master's degree in GeoAI at Zagazig University."
    short_ar = "أحمد شحته مهندس ذكاء اصطناعي وقائد مشاريع تقنية معتمد PMP، مقيم في جدة بالمملكة العربية السعودية. يبني وكلاء ذكاء اصطناعي وحلول أرشفة ذكية وGeoAI للمجموعات القابضة والشركات والمشاريع الحكومية في السعودية ومصر."
    cov = "".join(f'<li><a href="{u}" rel="noopener">{e(n)}, {e(d)}</a>: <span lang="ar">{e(t)}</span></li>' for n, d, u, t, _, _ in PRESS)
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
  <figure><img src="/assets/img/ahmed-shehta-portrait.webp" alt="Ahmed Shehta official portrait" loading="lazy"><figcaption>Official portrait <a href="{PHOTO}">Download</a></figcaption></figure>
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


# ---------------------------------------------------------------- GhostShield
GS_ZIP = "/ghostshield/GhostShield_v2.3_AhmedShehta.zip"
GS_APPS = ["WhatsApp Web", "Telegram Web", "Facebook & Messenger", "Instagram Direct", "LinkedIn Messaging", "X (Twitter) DMs", "Discord Web", "Slack Web", "Windows desktop apps"]
GS = {
 "en": dict(
  path="/ghostshield/", title="GhostShield – hide chats while screen sharing (free tool)",
  desc="GhostShield is a free 230 KB tool by Ahmed Shehta. Your chats stay sharp on your screen and show as solid black to everyone in Zoom, Google Meet and Teams screen shares. Windows 10/11, Chrome and Edge.",
  crumb="Home", kick="Free privacy tool · Windows + Chrome/Edge",
  h1="Share your whole screen. Not your WhatsApp.",
  lead="GhostShield keeps WhatsApp, Slack and every chat sharp on your screen, and solid black for everyone watching your Zoom, Meet or Teams share. No blur, no manual windows, nothing to remember.",
  dl="Download free (v2.3)", watch="Watch the 30-second demo", meta="230 KB · Windows 10/11 · Chrome & Edge · no account",
  stats=[("230 KB", "total download"), ("10 sec", "to set up"), ("9+", "chat apps covered"), ("$0", "free for personal and work use")],
  demo_h="See it in one shot", demo_p="A real screen recording. Your monitor shows the chat. The meeting shows black.",
  cmp_h="Why not just a blur extension?",
  bad_t="Blur extensions", bad=["Blur your own view too, so you can't read your messages.", "Un-blur the moment your mouse hovers over a chat, live on the stream.", "Only change the page's CSS. They have no control over what the screen capture sends."],
  good_t="GhostShield", good=["Your chats stay 100% sharp for you. No eye strain.", "Uses Windows' own capture exclusion (SetWindowDisplayAffinity, WDA_EXCLUDEFROMCAPTURE), so Zoom, Meet and Teams capture solid black.", "Switches automatically: open a chat tab and it's shielded, go back to work and sharing continues."],
  apps_h="Works with", apps_more="+ any website you add",
  steps_h="Running in 10 seconds", steps=[("Download", "Get the 230 KB ZIP and extract it anywhere."), ("Run the installer", "Double-click Install_GhostShield.bat. It registers the small Windows companion and opens Chrome's extensions page."), ("Load the extension", "Click “Load unpacked” and pick the Extension folder. Done.")],
  faq_h="Questions", faq=[("Is GhostShield free?", "Yes. GhostShield is free for personal and professional use. There is no account, subscription or tracking."), ("Does it work with Zoom, Google Meet and Microsoft Teams?", "Yes. It uses a Windows display setting that screen-capture apps respect, so Zoom, Google Meet, Microsoft Teams and other recorders capture the shielded window as solid black."), ("Can I still read my chats while sharing?", "Yes. That is the point: your screen stays perfectly sharp. Only the people watching the share see black."), ("Which systems does it support?", "Windows 10 and Windows 11, with Google Chrome or Microsoft Edge. It does not run on macOS or Linux."), ("Who made GhostShield?", "Ahmed Shehta, an AI Engineer and Technical Project Lead in Jeddah, Saudi Arabia.")],
  share_h="Know someone who shares their screen all day?", share_p="Send them GhostShield. It saves one awkward meeting at a time.", copy="Copy link", copied="Link copied",
  by="Built by", by_t="Ahmed Shehta, AI Engineer & Technical Project Lead (PMP). Need a custom tool like this for your team?", by_cta="Talk to me", other="/ar/ghostshield/", other_l="عربي"),
 "ar": dict(
  path="/ar/ghostshield/", title="GhostShield – إخفاء واتساب والمحادثات أثناء مشاركة الشاشة (مجاني)",
  desc="GhostShield أداة مجانية حجمها 230 كيلوبايت من أحمد شحته: تبقى محادثاتك واضحة أمامك، وتظهر سوداء بالكامل لكل من يشاهد مشاركة الشاشة في Zoom وGoogle Meet وTeams. لنظام Windows 10/11 ومتصفحي Chrome وEdge.",
  crumb="الرئيسية", kick="أداة خصوصية مجانية · Windows مع Chrome أو Edge",
  h1="شارك شاشتك كاملة، من دون واتساب.",
  lead="يُبقي GhostShield واتساب وSlack وكل محادثاتك واضحة أمامك، وسوداء تمامًا لكل من يشاهد مشاركة شاشتك في Zoom أو Meet أو Teams. لا تشويش، ولا نوافذ تُدار يدويًا، ولا شيء عليك تذكّره.",
  dl="تحميل مجاني (الإصدار 2.3)", watch="شاهد العرض (30 ثانية)", meta="230 كيلوبايت · Windows 10/11 · Chrome وEdge · بلا حساب",
  stats=[("230 KB", "حجم التحميل"), ("10 ثوانٍ", "للتثبيت"), ("+9", "تطبيقات محادثة"), ("مجانًا", "للاستخدام الشخصي والمهني")],
  demo_h="الفرق في لقطة واحدة", demo_p="تسجيل حقيقي للشاشة: شاشتك تعرض المحادثة، والاجتماع يرى اللون الأسود.",
  cmp_h="لماذا لا تكفي إضافات التشويش (Blur)؟",
  bad_t="إضافات التشويش", bad=["تشوّش الرؤية عليك أنت أيضًا، فلا تستطيع قراءة رسائلك.", "يزول التشويش بمجرد مرور المؤشر على المحادثة، أمام الجميع.", "تعدّل تنسيق الصفحة فقط، ولا تتحكم فيما يُرسَل فعلًا في مشاركة الشاشة."],
  good_t="GhostShield", good=["محادثاتك واضحة تمامًا أمامك، دون إجهاد للعين.", "يستخدم خاصية الاستبعاد من الالتقاط في Windows ‏(SetWindowDisplayAffinity)، فيلتقط Zoom وMeet وTeams لونًا أسود.", "يعمل تلقائيًا: افتح تبويب المحادثة فيُحجب، وارجع إلى عملك فتستمر المشاركة."],
  apps_h="يعمل مع", apps_more="+ أي موقع تضيفه",
  steps_h="جاهز خلال 10 ثوانٍ", steps=[("حمّل الأداة", "نزّل ملف ZIP بحجم 230 كيلوبايت وفك ضغطه في أي مكان."), ("شغّل المثبّت", "انقر مرتين على Install_GhostShield.bat، فيُسجّل المكوّن الصغير في Windows ويفتح صفحة الإضافات في Chrome."), ("حمّل الإضافة", "اختر «Load unpacked» ثم مجلد Extension. انتهى.")],
  faq_h="أسئلة شائعة", faq=[("هل GhostShield مجاني؟", "نعم، مجاني للاستخدام الشخصي والمهني، بلا حساب ولا اشتراك ولا تتبّع."), ("هل يعمل مع Zoom وGoogle Meet وMicrosoft Teams؟", "نعم. يعتمد على إعداد عرض في Windows تحترمه تطبيقات التقاط الشاشة، فيظهر الجزء المحجوب أسود في Zoom وMeet وTeams وبرامج التسجيل."), ("هل أستطيع قراءة محادثاتي أثناء المشاركة؟", "نعم، وهذه فكرته: شاشتك تبقى واضحة تمامًا، ومن يشاهد المشاركة فقط يرى الأسود."), ("ما الأنظمة المدعومة؟", "Windows 10 وWindows 11 مع Google Chrome أو Microsoft Edge. لا يعمل على macOS أو Linux."), ("من صمّم GhostShield؟", "أحمد شحته، مهندس ذكاء اصطناعي وقائد مشاريع تقنية في جدة بالمملكة العربية السعودية.")],
  share_h="تعرف شخصًا يشارك شاشته طوال اليوم؟", share_p="أرسل له GhostShield، ووفّر عليه موقفًا محرجًا في الاجتماع القادم.", copy="نسخ الرابط", copied="تم نسخ الرابط",
  by="من تطوير", by_t="أحمد شحته، مهندس ذكاء اصطناعي وقائد مشاريع تقنية (PMP). هل تحتاج أداة مخصصة كهذه لفريقك؟", by_cta="تواصل معي", other="/ghostshield/", other_l="English"),
}


def ghostshield(lang):
    from urllib.parse import quote
    g = GS[lang]
    ar = lang == "ar"
    home_u = "/ar/" if ar else "/"
    url = SITE + g["path"]
    app = {"@type": "SoftwareApplication", "@id": SITE + "/ghostshield/#app", "name": "GhostShield", "softwareVersion": "2.3", "applicationCategory": "SecurityApplication", "operatingSystem": "Windows 10, Windows 11", "browserRequirements": "Google Chrome or Microsoft Edge", "description": g["desc"], "url": url, "downloadUrl": SITE + GS_ZIP, "fileSize": "230KB", "image": SITE + "/assets/img/gs-compare.webp", "screenshot": SITE + "/assets/img/gs-compare.webp", "inLanguage": lang, "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "author": {"@id": PERSON_ID}}
    faqld = {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]}
    vid = {"@type": "VideoObject", "name": "GhostShield demo", "description": g["demo_p"], "thumbnailUrl": SITE + "/assets/img/gs-poster.webp", "contentUrl": SITE + "/ghostshield/ghostshield_video.mp4", "uploadDate": "2026-12-01", "duration": "PT30S"}
    graph = [PERSON, WEBSITE, app, faqld, vid, crumbs_ld([(g["crumb"], home_u), ("GhostShield", g["path"])])]
    alt = [("en", "/ghostshield/"), ("ar", "/ar/ghostshield/")]
    stats_h = "".join(f"<div><b>{e(a)}</b>{e(b)}</div>" for a, b in g["stats"])
    li = lambda xs: "".join(f"<li>{e(x)}</li>" for x in xs)
    apps = "".join(f"<span>{e(a)}</span>" for a in GS_APPS) + f'<span class="more">{e(g["apps_more"])}</span>'
    steps = "".join(f'<li><b>{i + 1}</b><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, (t, d) in enumerate(g["steps"]))
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in g["faq"])
    su = quote(url, safe="")
    st = quote(g["h1"] + " " + url, safe="")
    share = (f'<a class="btn" href="https://wa.me/?text={st}" target="_blank" rel="noopener">{icon("whatsapp", 18)}WhatsApp</a>'
             f'<a class="btn" href="https://www.linkedin.com/sharing/share-offsite/?url={su}" target="_blank" rel="noopener">{icon("linkedin", 18)}LinkedIn</a>'
             f'<a class="btn" href="https://www.facebook.com/sharer/sharer.php?u={su}" target="_blank" rel="noopener">{icon("facebook", 18)}Facebook</a>'
             f'<button class="btn" type="button" data-share="{url}" data-done="{e(g["copied"])}">{e(g["copy"])}</button>')
    dl = f'<a class="btn p" href="{GS_ZIP}" download data-dl>{e(g["dl"])}</a>'
    body = head(g["path"], g["title"], g["desc"], graph, lang=lang, alt=alt, image="/assets/img/gs-compare.webp") + header(g["path"], lang) + f'''
<section class="band gshero"><div class="w gsgrid">
 <div>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{home_u}">{e(g["crumb"])}</a> / GhostShield · <a href="{g["other"]}" hreflang="{"en" if ar else "ar"}">{g["other_l"]}</a></nav>
  <p class="kick">{e(g["kick"])}</p>
  <h1>{e(g["h1"])}</h1>
  <p class="lead">{e(g["lead"])}</p>
  <div class="cta">{dl}<a class="btn" href="#demo">{e(g["watch"])}</a></div>
  <p class="mut gsmeta">{e(g["meta"])}</p>
 </div>
 <figure class="gsshot"><img src="/assets/img/gs-compare.webp" width="1280" height="720" alt="{e(g["demo_p"])}" fetchpriority="high"></figure>
</div>
<div class="w"><div class="stats gsstats">{stats_h}</div></div></section>
<section class="band" id="demo" style="background:var(--paper)"><div class="w">
 <h2>{e(g["demo_h"])}</h2><p class="lead">{e(g["demo_p"])}</p>
 <video class="gsvid" controls preload="none" playsinline poster="/assets/img/gs-poster.webp" width="1280" height="720"><source src="/ghostshield/ghostshield_video.mp4" type="video/mp4"></video>
</div></section>
<section class="band"><div class="w">
 <h2>{e(g["cmp_h"])}</h2>
 <div class="gscmp"><div class="bad"><h3>{e(g["bad_t"])}</h3><ul>{li(g["bad"])}</ul></div><div class="good"><h3>{e(g["good_t"])}</h3><ul>{li(g["good"])}</ul></div></div>
</div></section>
<section class="band" style="padding-top:0"><div class="w"><h2>{e(g["apps_h"])}</h2><div class="gsapps">{apps}</div></div></section>
<section class="band" style="background:var(--paper)"><div class="w"><h2>{e(g["steps_h"])}</h2><ol class="gssteps">{steps}</ol><div class="cta" style="margin-top:26px">{dl}</div></div></section>
<section class="band faq" id="faq"><div class="w" style="max-width:900px"><h2>{e(g["faq_h"])}</h2>{faq}</div></section>
<section class="band gsshare" style="background:var(--paper)"><div class="w">
 <h2>{e(g["share_h"])}</h2><p class="lead">{e(g["share_p"])}</p><div class="cta">{share}</div>
 <div class="gsby"><img src="/assets/img/ahmed-shehta-portrait.webp" alt="" width="56" height="56" loading="lazy"><p><span class="mut">{e(g["by"])}</span><br>{e(g["by_t"])} <a href="{home_u}#contact">{e(g["by_cta"])}</a></p></div>
</div></section>
''' + footer(lang)
    write(g["path"], body)


def notfound():
    body = head("/404.html", "Page not found – Ahmed Shehta", "This page does not exist.", [WEBSITE]).replace('content="index, follow, max-image-preview:large"', 'content="noindex"') + header("") + '''
<section class="band phead"><div class="w"><h1>This page isn't on the map.</h1><p class="lead">The link may be old. Try the <a href="/">home page</a>, <a href="/projects/">projects</a> or <a href="/services/">services</a>.</p></div></section>
''' + footer()
    write("/404.html", body)


def sitemap():
    pages = ["/", "/ar/", "/services/", "/projects/"] + [f"/projects/{c['slug']}/" for c in CASES] + ["/about/", "/press/", "/ghostshield/", "/ar/ghostshield/"]
    imgs = {"/": [PHOTO, "/assets/img/press-nsdi-students-briefing.jpg"], "/press/": [PHOTO], "/ghostshield/": ["/assets/img/gs-compare.webp"]}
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
    home(); arabic(); services(); projects_index(); about(); press_page(); ghostshield("en"); ghostshield("ar"); notfound(); sitemap()
    for i, c in enumerate(CASES):
        case_page(c, i)
    print("built")
