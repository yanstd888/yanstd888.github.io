#!/usr/bin/env python3
"""Generate the static pages of yanstd.dev from one data source.

Outputs (relative to the repo root):
  index.html      English, canonical root  (hreflang en + x-default)
  id/index.html   Bahasa Indonesia         (hreflang id)
  404.html
  sitemap.xml

Run from anywhere:  python3 scripts/build.py
Edit the content in this file only; do not hand-edit the generated HTML.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://yanstd.dev"
UPDATED = "2026-12-19"          # bump when content changes (feeds sitemap + JSON-LD dateModified)
STARS_AS_OF = {"en": "Dec 3, 2026", "id": "3 Des 2026"}

PERSON_ID = f"{BASE}/#person"

# ---------------------------------------------------------------------------
# Projects. `site` = dedicated subdomain once it is live (e.g. https://9routerx.yanstd.dev/).
# While it is None the card links to GitHub only.
# ---------------------------------------------------------------------------
PROJECTS = [
    dict(
        key="9routerx", name="9RouterX", hot=True,
        url="https://github.com/yanstd888/9routerx", site=None, kind="code",
        lang=["Go", "Svelte"], license="MIT",
        tagline=dict(en="Local AI gateway, Go + Svelte 5", id="AI gateway lokal, Go + Svelte 5"),
        desc=dict(
            en="An AI gateway that runs on your own machine: multi-provider routing, embedded dashboard, per-key cost limits, a three-tier circuit breaker and semantic cache. A fork of 9router-go with a fuller feature set.",
            id="Gateway AI yang jalan di komputer sendiri: routing multi-provider, dashboard ter-embed, per-key cost limit, circuit breaker tiga tingkat, dan semantic cache. Fork dari 9router-go dengan set fitur yang lebih lengkap.",
        ),
        facts=dict(
            en=["<span><b>296</b> GitHub stars</span>", "<span>open source MIT</span>", "<span>v1.5.74 · Dec 2, 2026</span>", '<span class="new">most active</span>'],
            id=["<span><b>296</b> bintang GitHub</span>", "<span>open source MIT</span>", "<span>v1.5.74 · 2 Des 2026</span>", '<span class="new">paling aktif</span>'],
        ),
        ld_desc=dict(
            en="Local AI gateway in Go and Svelte 5 with multi-provider routing, per-key cost limits, a three-tier circuit breaker and semantic cache.",
            id="Gateway AI lokal berbasis Go dan Svelte 5 dengan routing multi-provider, per-key cost limit, circuit breaker tiga tingkat, dan semantic cache.",
        ),
    ),
    dict(
        key="awesome-free-ai", name="awesome-free-ai", hot=False,
        url="https://github.com/yanstd888/awesome-free-ai", site=None, kind="code",
        lang=[], license=None,
        tagline=dict(en="Catalog of free AI, open source", id="Katalog AI gratis, open source"),
        desc=dict(
            en="A curated open-source catalog of free AI: models, APIs and tools you can use at no cost, built for developers worldwide.",
            id="Katalog open source berisi AI gratis pilihan: model, API, dan tools yang bisa dipakai tanpa biaya, dibuat untuk developer di seluruh dunia.",
        ),
        facts=dict(
            en=["<span>open source</span>", "<span>free models, APIs, tools</span>", '<span class="new">new</span>'],
            id=["<span>open source</span>", "<span>model, API, tools gratis</span>", '<span class="new">baru</span>'],
        ),
        ld_desc=dict(
            en="Curated open-source catalog of free AI models, APIs and tools.",
            id="Katalog open source berisi model, API, dan tools AI gratis pilihan.",
        ),
    ),
    dict(
        key="humanizer-lint", name="humanizer-lint", hot=False,
        url="https://github.com/yanstd888/humanizer-lint", site=None, kind="code",
        lang=["JavaScript"], license=None,
        tagline=dict(en="Prose linter against robotic AI tone", id="Linter prose anti-nada-AI"),
        desc=dict(
            en="Flags stiff or machine-sounding sentences before you ship an article, caption or UI text. Runs locally with zero dependencies, supports 8 languages and is used as a skill by AI agents.",
            id="Menandai kalimat yang kaku atau terdengar buatan sebelum kamu kirim artikel, caption, atau UI text. Jalan lokal tanpa dependensi, 8 bahasa, dipakai sebagai skill oleh AI agent.",
        ),
        facts=dict(
            en=["<span><b>118</b> GitHub stars</span>", "<span>on npm &amp; skills.sh</span>", "<span>zero dependency</span>"],
            id=["<span><b>118</b> bintang GitHub</span>", "<span>tersedia di npm &amp; skills.sh</span>", "<span>zero dependency</span>"],
        ),
        ld_desc=dict(
            en="Zero-dependency prose linter in 8 languages that flags stiff or AI-sounding sentences. Available on npm and skills.sh.",
            id="Linter prose anti-nada-AI zero dependency dalam 8 bahasa untuk menandai kalimat kaku atau buatan AI. Tersedia di npm dan skills.sh.",
        ),
    ),
    dict(
        key="supertoken", name="SuperToken", hot=False,
        url="https://std.ai.id/", site=None, kind="service",
        lang=[], license=None,
        tagline=dict(en="AI tokens and free models", id="Token AI dan model gratis"),
        desc=dict(
            en="SuperToken sells AI tokens and also offers free models. Home: std.ai.id. Not related to SuperTokens, the open-source authentication software.",
            id="SuperToken menjual token AI dan juga menyediakan model gratis. Situs: std.ai.id. Tidak terkait dengan SuperTokens, software autentikasi open source.",
        ),
        facts=dict(
            en=["<span>std.ai.id</span>", "<span>paid tokens + free models</span>"],
            id=["<span>std.ai.id</span>", "<span>token berbayar + model gratis</span>"],
        ),
        ld_desc=dict(
            en="AI token service at std.ai.id that sells AI tokens and also offers free models.",
            id="Layanan token AI di std.ai.id yang menjual token AI dan juga menyediakan model gratis.",
        ),
    ),
    dict(
        key="smc-scalper", name="Institutional SMC Scalper MT5", hot=False,
        url="https://github.com/yanstd888/institutional-smc-scalper-mt5", site=None, kind="code",
        lang=["MQL5"], license=None,
        tagline=dict(en="XAUUSD Expert Advisor for MetaTrader 5", id="Expert Advisor XAUUSD untuk MetaTrader 5"),
        desc=dict(
            en="Smart Money Concepts (SMC/ICT) and MSNR Expert Advisor for gold, with a six-and-a-half-year real-tick backtest. Non-martingale, risk calculated per position.",
            id="EA Smart Money Concepts (SMC/ICT) dan MSNR untuk gold, dengan backtest real-tick enam setengah tahun. Non-martingale, risiko dihitung per posisi.",
        ),
        facts=dict(
            en=["<span><b>92</b> GitHub stars</span>", "<span>6.5-year real-tick backtest</span>", "<span>PF 1.42, max DD 10.2%</span>"],
            id=["<span><b>92</b> bintang GitHub</span>", "<span>backtest 6.5 tahun real-tick</span>", "<span>PF 1.42, max DD 10.2%</span>"],
        ),
        ld_desc=dict(
            en="XAUUSD (Gold) Expert Advisor for MetaTrader 5 based on Smart Money Concepts (SMC/ICT) and MSNR, no martingale.",
            id="Expert Advisor XAUUSD (Gold) untuk MetaTrader 5 berbasis Smart Money Concepts (SMC/ICT) dan MSNR tanpa martingale.",
        ),
    ),
    dict(
        key="aiclub-subdomains", name="AICLUB Free Subdomains", hot=False,
        url="https://github.com/yanstd888/free-subdomain-aiclub-ai-id", site="https://aiclub.ai.id/", kind="code",
        lang=[], license=None,
        tagline=dict(en="Free developer subdomains + DNS guides", id="Subdomain developer gratis + panduan DNS"),
        desc=dict(
            en="Free subdomains with .ai.id, .web.id, .cv and more, plus step-by-step Cloudflare DNS setup guides.",
            id="Layanan subdomain gratis dengan pilihan .ai.id, .web.id, .cv, dan lainnya, plus panduan setup Cloudflare DNS langkah demi langkah.",
        ),
        facts=dict(
            en=["<span><b>54</b> GitHub stars</span>", "<span>4+ TLD choices</span>", "<span>claim via aiclub.ai.id</span>"],
            id=["<span><b>54</b> bintang GitHub</span>", "<span>4+ pilihan TLD</span>", "<span>klaim via aiclub.ai.id</span>"],
        ),
        ld_desc=dict(
            en="Free developer subdomain service (.ai.id, .web.id, .cv) with Cloudflare DNS guides.",
            id="Layanan subdomain developer gratis (.ai.id, .web.id, .cv) beserta panduan DNS Cloudflare.",
        ),
    ),
    dict(
        key="node2mint", name="Node2Mint", hot=False,
        url="https://github.com/yanstd888/node2mint", site=None, kind="code",
        lang=[], license="MIT",
        tagline=dict(en="Self-hosted AI marketplace", id="Marketplace AI self-hosted"),
        desc=dict(
            en="An AI marketplace with a token billing engine, OpenAI-compatible API gateway, automatic provider failover and an affiliate commission system. Open source.",
            id="Marketplace AI dengan token billing engine, gateway API kompatibel OpenAI, failover provider otomatis, dan sistem komisi afiliasi. Open source.",
        ),
        facts=dict(
            en=["<span><b>86</b> GitHub stars</span>", "<span>open source MIT</span>", "<span>QRIS + gateway</span>"],
            id=["<span><b>86</b> bintang GitHub</span>", "<span>open source MIT</span>", "<span>QRIS + gateway</span>"],
        ),
        ld_desc=dict(
            en="Self-hosted AI marketplace with token billing, an OpenAI-compatible API gateway, automatic failover and QRIS payments.",
            id="Marketplace AI self-hosted dengan token billing engine, gateway API kompatibel OpenAI, failover otomatis, dan pembayaran QRIS.",
        ),
    ),
]

SAME_AS = [
    "https://github.com/yanstd888",
    "https://x.com/yanstd88",
    "https://www.threads.com/@yanstd888",
    "https://www.instagram.com/yanstd888",
    "https://www.tiktok.com/@yanstd88",
    "https://t.me/aiclub_id",
    "https://aiclub.ai.id/",
    "https://yans.ai.id/",
    "https://yanstd.web.id/",
]

# ---------------------------------------------------------------------------
# Per-language copy
# ---------------------------------------------------------------------------
L = {
    "en": dict(
        lang="en", locale="en_US", other_locale="id_ID", path="/", alt_path="/id/",
        title="Muhammad Dian (Yanstd) — Independent Builder of Open-Source AI Tools",
        description="Muhammad Dian (Yanstd), independent developer in Batam, Indonesia. Builds 9RouterX (AI gateway), awesome-free-ai, humanizer-lint and SuperToken.",
        og_title="Muhammad Dian (Yanstd) — Independent Builder & Open-Source Creator",
        og_desc="Builds the 9RouterX AI gateway, awesome-free-ai, humanizer-lint, SuperToken and more. Everything listed runs and is used daily.",
        og_alt="yanstd.dev: independent builder who uses his own products",
        skip="Skip to content", nav_label="Main navigation",
        nav=[("#projects", "Projects"), ("#network", "Network"), ("#faq", "FAQ")],
        lang_link=("/id/", "id", "Bahasa Indonesia"),
        font_label="Switch to sans-serif font", font_label_back="Back to monospace font", font_title="Change typeface",
        h1="Independent builder who <em>uses his own products</em>.",
        lead="I'm <strong>Muhammad Dian (Yanstd)</strong> from Batam, Indonesia. I build open-source AI gateways, a catalog of free AI, a prose linter, AI token services and a MetaTrader 5 Expert Advisor. Everything on this page runs, and I use it myself every day.",
        cta1="See active projects", cta2="GitHub profile",
        loc='Batam, Riau Islands, Indonesia · WIB (UTC+7) · Chat about projects: <a href="https://t.me/aiclub_id">Telegram @aiclub_id</a>',
        strip=["<span><b>646+</b> stars across the main repos</span>", "<span><b>7</b> active products</span>", "<span>star data: <b>Dec 3, 2026</b></span>"],
        projects_id="projects", projects_h="Active projects",
        projects_sub="Order is not a ranking. Star counts were taken from GitHub on the date shown above and are not live.",
        site_label="Site",
        network_id="network", network_h="Network & contact",
        network_sub="I run everything below myself. For project talk, collaboration or web work, Telegram is the fastest route.",
        net1_h="Products & services",
        net1=[("https://aiclub.ai.id/", "aiclub.ai.id", "AI directory + free subdomains"),
              ("https://toko.aiclub.ai.id", "toko.aiclub.ai.id", "app marketplace"),
              ("https://std.ai.id/", "std.ai.id", "SuperToken: AI tokens + free models"),
              ("https://yans.ai.id/", "yans.ai.id", "official links & services"),
              ("https://yanstd.web.id/", "yanstd.web.id", "web dev portfolio")],
        net2_h="Community & profiles",
        net2=[("https://t.me/aiclub_id", "t.me/aiclub_id", "Telegram channel"),
              ("https://t.me/aiclubstorebot", "t.me/aiclubstorebot", "store bot"),
              ("https://github.com/yanstd888", "github.com/yanstd888", "all repos"),
              ("https://x.com/yanstd88", "x.com/yanstd88", "X / Twitter"),
              ("https://github.com/sponsors/yanstd888", "GitHub Sponsors", "support open source")],
        faq_id="faq", faq_h="Frequently asked", faq_sub="Real questions that arrive via Telegram and GitHub, answered briefly.",
        faq=[
            ("Who is Muhammad Dian (Yanstd)?",
             "Muhammad Dian, online as Yanstd and yanstd888, is an independent software builder in Batam, Indonesia. He builds open-source AI tools (9RouterX, awesome-free-ai, humanizer-lint) and runs AICLUB (aiclub.ai.id) and SuperToken (std.ai.id)."),
            ("What is 9RouterX and who is it for?",
             "A local AI gateway written in Go and Svelte 5: one OpenAI-compatible endpoint for all providers, with a dashboard, per-key cost limits, a three-tier circuit breaker, semantic cache and failover. Aimed at developers who already pay for several API keys and want one place to manage them. Repo: github.com/yanstd888/9routerx."),
            ("What is awesome-free-ai?",
             "An open-source catalog of free AI models, APIs and tools, maintained at github.com/yanstd888/awesome-free-ai."),
            ("What is SuperToken (std.ai.id)?",
             "SuperToken is an AI token service at std.ai.id that sells AI tokens and also offers free models. It is not related to SuperTokens, the open-source authentication software."),
            ("Who is humanizer-lint for?",
             "Anyone whose writing often goes through AI and who wants to be sure the result doesn't sound like a robot. The linter runs locally with no upload, supports 8 languages and installs as an AI-agent skill via npm or skills.sh."),
            ("How do I get a free .ai.id subdomain?",
             "Open aiclub.ai.id, pick an available subdomain, register for free, then point its DNS at your host (Cloudflare, Vercel and GitHub Pages all work). The full guide is in the free-subdomain-aiclub-ai-id repo."),
            ("Does the MT5 Expert Advisor use martingale?",
             "No. Institutional SMC Scalper MT5 uses fixed risk per position, with no martingale and no grid. The 6.5-year real-tick backtest is in the repo so you can check the numbers yourself."),
            ("Where do I reach out for collaboration or web work?",
             "Telegram @aiclub_id for the community, or the consultation form at yanstd.web.id. For repository matters, open an issue in the relevant repo."),
        ],
        footer_l="yanstd.dev · built in Batam, Indonesia", updated="Updated Dec 19, 2026", source="source",
        ld_profile="Muhammad Dian (Yanstd) — Independent Builder & Open-Source Portfolio",
        ld_person_desc="Independent builder from Batam, Indonesia who builds open-source AI gateways (9RouterX), a catalog of free AI (awesome-free-ai), a prose linter (humanizer-lint), AI token services (SuperToken), the AICLUB subdomain platform and a MetaTrader 5 Expert Advisor.",
        ld_job="Independent Software Builder & Founder",
        ld_list="Open-source projects and active products by Yanstd",
        ld_site_desc="Official site of Muhammad Dian (Yanstd): independent builder of open-source AI tools.",
        nf_title="Page not found — yanstd.dev", nf_h="Page not found.", nf_p="That address doesn't exist. Head back to the", nf_a="home page",
    ),
    "id": dict(
        lang="id", locale="id_ID", other_locale="en_US", path="/id/", alt_path="/",
        title="Muhammad Dian (Yanstd) — Builder Independen Tool AI Open Source",
        description="Muhammad Dian (Yanstd), developer independen dari Batam, Indonesia. Pembuat 9RouterX (AI gateway), awesome-free-ai, humanizer-lint, dan SuperToken.",
        og_title="Muhammad Dian (Yanstd) — Builder Independen & Open Source Creator",
        og_desc="Membangun AI gateway 9RouterX, awesome-free-ai, humanizer-lint, SuperToken, dan lainnya. Semua yang tercantum berjalan dan dipakai setiap hari.",
        og_alt="yanstd.dev: builder independen yang memakai produknya sendiri",
        skip="Langsung ke konten", nav_label="Navigasi utama",
        nav=[("#proyek", "Proyek"), ("#jaringan", "Jaringan"), ("#tanya", "Tanya")],
        lang_link=("/", "en", "English"),
        font_label="Ganti jenis huruf ke sans-serif", font_label_back="Kembali ke jenis huruf monospace", font_title="Ganti jenis huruf",
        h1="Builder independen yang <em>memakai produknya sendiri</em>.",
        lead="Saya <strong>Muhammad Dian (Yanstd)</strong> dari Batam, Indonesia. Saya membangun gateway AI open source, katalog AI gratis, linter prose, layanan token AI, dan Expert Advisor MetaTrader 5. Semua proyek di halaman ini berjalan dan saya pakai sendiri setiap hari.",
        cta1="Lihat proyek aktif", cta2="Profil GitHub",
        loc='Batam, Kepulauan Riau, Indonesia · Waktu WIB · Ngobrol santai soal proyek: <a href="https://t.me/aiclub_id">Telegram @aiclub_id</a>',
        strip=["<span><b>646+</b> bintang di repo utama</span>", "<span><b>7</b> produk aktif</span>", "<span>data bintang: <b>3 Des 2026</b></span>"],
        projects_id="proyek", projects_h="Proyek aktif",
        projects_sub="Urutan bukan peringkat. Angka bintang diambil dari GitHub pada tanggal di atas, bukan live.",
        site_label="Situs",
        network_id="jaringan", network_h="Jaringan & kontak",
        network_sub="Semua hal di bawah ini saya kelola sendiri. Kalau mau diskusi proyek, kolaborasi, atau jasa web, jalur tercepatnya Telegram.",
        net1_h="Produk & layanan",
        net1=[("https://aiclub.ai.id/", "aiclub.ai.id", "direktori AI + subdomain gratis"),
              ("https://toko.aiclub.ai.id", "toko.aiclub.ai.id", "marketplace aplikasi"),
              ("https://std.ai.id/", "std.ai.id", "SuperToken: token AI + model gratis"),
              ("https://yans.ai.id/", "yans.ai.id", "tautan & layanan resmi"),
              ("https://yanstd.web.id/", "yanstd.web.id", "portfolio web dev")],
        net2_h="Komunitas & profil",
        net2=[("https://t.me/aiclub_id", "t.me/aiclub_id", "kanal Telegram"),
              ("https://t.me/aiclubstorebot", "t.me/aiclubstorebot", "bot toko"),
              ("https://github.com/yanstd888", "github.com/yanstd888", "semua repo"),
              ("https://x.com/yanstd88", "x.com/yanstd88", "X / Twitter"),
              ("https://github.com/sponsors/yanstd888", "GitHub Sponsors", "dukung open source")],
        faq_id="tanya", faq_h="Tanya yang sering masuk", faq_sub="Pertanyaan asli yang datang lewat Telegram dan GitHub, dijawab singkat.",
        faq=[
            ("Siapa Muhammad Dian (Yanstd)?",
             "Muhammad Dian, dikenal online sebagai Yanstd dan yanstd888, adalah builder software independen di Batam, Indonesia. Ia membangun tool AI open source (9RouterX, awesome-free-ai, humanizer-lint) dan mengelola AICLUB (aiclub.ai.id) serta SuperToken (std.ai.id)."),
            ("Apa itu 9RouterX dan untuk siapa?",
             "Gateway AI lokal berbasis Go dan Svelte 5: satu titik masuk OpenAI-compatible untuk semua provider, dengan dashboard, cost limit per key, circuit breaker tiga tingkat, semantic cache, dan failover. Cocok untuk developer yang sudah bayar banyak API key dan ingin satu tempat untuk mengaturnya. Repo: github.com/yanstd888/9routerx."),
            ("Apa itu awesome-free-ai?",
             "Katalog open source berisi model, API, dan tools AI gratis, dikelola di github.com/yanstd888/awesome-free-ai."),
            ("Apa itu SuperToken (std.ai.id)?",
             "SuperToken adalah layanan token AI di std.ai.id yang menjual token AI dan juga menyediakan model gratis. Tidak terkait dengan SuperTokens, software autentikasi open source."),
            ("Untuk siapa humanizer-lint dibuat?",
             "Untuk siapa pun yang tulisannya sering dikirim lewat AI dan ingin memastikan hasilnya tidak terdengar seperti robot. Linter berjalan lokal, tanpa upload, 8 bahasa, dan bisa dipasang sebagai skill AI agent lewat npm atau skills.sh."),
            ("Bagaimana cara mendapatkan subdomain .ai.id gratis?",
             "Buka aiclub.ai.id, pilih subdomain yang tersedia, daftar gratis, lalu arahkan DNS-nya ke hosting kamu (Cloudflare, Vercel, GitHub Pages, semuanya bisa). Panduan lengkapnya ada di repo free-subdomain-aiclub-ai-id."),
            ("Apakah EA MT5-nya pakai martingale?",
             "Tidak. Institutional SMC Scalper MT5 memakai risiko tetap per posisi, tanpa martingale dan tanpa grid. Backtest real-tick 6,5 tahun tersedia di repo agar kamu bisa cek sendiri angkanya."),
            ("Mau ikut kolaborasi atau butuh jasa web, hubungi ke mana?",
             "Telegram @aiclub_id untuk komunitas, atau lewat formulir konsultasi di yanstd.web.id. Untuk urusan repositori, buka issue langsung di repo terkait."),
        ],
        footer_l="yanstd.dev · dibangun di Batam, Indonesia", updated="Diperbarui 19 Des 2026", source="source",
        ld_profile="Muhammad Dian (Yanstd) — Portfolio Builder Independen & Open Source",
        ld_person_desc="Builder independen dari Batam, Indonesia yang membangun gateway AI open source (9RouterX), katalog AI gratis (awesome-free-ai), linter prose (humanizer-lint), layanan token AI (SuperToken), platform subdomain AICLUB, dan Expert Advisor MetaTrader 5.",
        ld_job="Independent Software Builder & Founder",
        ld_list="Proyek open source & produk aktif Yanstd",
        ld_site_desc="Situs resmi Muhammad Dian (Yanstd): builder independen tool AI open source.",
        nf_title="Halaman tidak ditemukan — yanstd.dev", nf_h="Halaman tidak ditemukan.", nf_p="Alamat itu tidak ada. Kembali ke", nf_a="beranda",
    ),
}

GLYPH = """██╗   ██╗ █████╗ ███╗   ██╗███████╗████████╗██████╗
╚██╗ ██╔╝██╔══██╗████╗  ██║██╔════╝╚══██╔══╝██╔══██╗
 ╚████╔╝ ███████║██╔██╗ ██║███████╗   ██║   ██║  ██║
  ╚██╔╝  ██╔══██║██║╚██╗██║╚════██║   ██║   ██║  ██║
   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝╚══════╝   ╚══════╝╚═════╝"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def json_ld(c, lg):
    page = BASE + c["path"]
    items = []
    for i, p in enumerate(PROJECTS, 1):
        if p["kind"] == "service":
            node = {"@type": "Service", "name": p["name"], "description": p["ld_desc"][lg],
                    "url": p["site"] or p["url"], "provider": {"@id": PERSON_ID}}
        else:
            node = {"@type": "SoftwareSourceCode", "name": p["name"], "description": p["ld_desc"][lg],
                    "codeRepository": p["url"], "author": {"@id": PERSON_ID}}
            if p["lang"]:
                node["programmingLanguage"] = p["lang"] if len(p["lang"]) > 1 else p["lang"][0]
            if p["license"] == "MIT":
                node["license"] = "https://opensource.org/licenses/MIT"
            if p["site"]:
                node["url"] = p["site"]
        node["position"] = i
        items.append(node)
    graph = [
        {"@type": "WebSite", "@id": f"{BASE}/#website", "url": BASE + "/", "name": "Yanstd",
         "description": c["ld_site_desc"], "inLanguage": ["en", "id"], "publisher": {"@id": PERSON_ID}},
        {"@type": "ProfilePage", "@id": page + "#profilepage", "url": page, "name": c["ld_profile"],
         "inLanguage": c["lang"], "dateModified": UPDATED, "isPartOf": {"@id": f"{BASE}/#website"},
         "mainEntity": {"@id": PERSON_ID}},
        {"@type": "Person", "@id": PERSON_ID, "name": "Muhammad Dian",
         "alternateName": ["Yanstd", "yanstd888", "YanSTD"], "jobTitle": c["ld_job"],
         "description": c["ld_person_desc"], "url": BASE + "/", "image": BASE + "/og-image.png",
         "address": {"@type": "PostalAddress", "addressLocality": "Batam", "addressRegion": "Kepulauan Riau", "addressCountry": "ID"},
         "knowsAbout": ["AI gateways", "Large language model routing", "Free AI models and APIs", "Go", "Svelte 5",
                        "JavaScript and Node.js", "Cloudflare Workers and Pages", "Generative Engine Optimization (GEO)",
                        "MQL5 automated trading (Smart Money Concepts)"],
         "sameAs": SAME_AS},
        {"@type": "Organization", "@id": f"{BASE}/#aiclub", "name": "AICLUB", "url": "https://aiclub.ai.id/",
         "founder": {"@id": PERSON_ID}},
        {"@type": "Organization", "@id": f"{BASE}/#supertoken", "name": "SuperToken", "url": "https://std.ai.id/",
         "founder": {"@id": PERSON_ID}},
        {"@type": "ItemList", "@id": page + "#projects", "name": c["ld_list"], "itemListElement": items},
        {"@type": "FAQPage", "@id": page + "#faq",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def project_html(p, lg, c):
    cls = "row hot" if p["hot"] else "row"
    site = ""
    facts = "".join(p["facts"][lg])
    if p["site"]:
        facts += f'<span><a href="{p["site"]}">{c["site_label"]}: {p["site"].split("//")[1].rstrip("/")}</a></span>'
    return f"""        <article class="{cls}">
          <div>
            <h3><a href="{p['url']}">{esc(p['name'])}</a></h3>
            <p class="tagline">{esc(p['tagline'][lg])}</p>
          </div>
          <div>
            <p class="desc">{p['desc'][lg]}</p>
            <p class="facts">{facts}</p>
          </div>
        </article>
"""


def net_list(rows):
    return "\n".join(f'            <li><a href="{u}">{esc(t)}</a><span>{esc(s)}</span></li>' for u, t, s in rows)


def page(lg):
    c = L[lg]
    url = BASE + c["path"]
    en_url, id_url = BASE + "/", BASE + "/id/"
    nav = "\n".join(f'      <a href="{h}">{t}</a>' for h, t in c["nav"])
    ll_href, ll_code, ll_text = c["lang_link"]
    faq_html = "\n".join(f"      <details>\n        <summary>{esc(q)}</summary>\n        <p>{esc(a)}</p>\n      </details>" for q, a in c["faq"])
    projects = "".join(project_html(p, lg, c) for p in PROJECTS)
    strip = "\n      ".join(c["strip"])
    return f"""<!doctype html>
<html lang="{c['lang']}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <!-- Generated by scripts/build.py: edit that file, not this one. -->

  <title>{esc(c['title'])}</title>
  <meta name="description" content="{esc(c['description'])}">
  <meta name="author" content="Muhammad Dian (Yanstd)">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
  <meta name="theme-color" content="#f4f6f3">

  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en" href="{en_url}">
  <link rel="alternate" hreflang="id" href="{id_url}">
  <link rel="alternate" hreflang="x-default" href="{en_url}">
  <link rel="alternate" type="text/plain" title="LLMs context" href="{BASE}/llms.txt">
  <link rel="me" href="https://github.com/yanstd888">
  <link rel="me" href="https://x.com/yanstd88">

  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
  <link rel="icon" type="image/png" sizes="128x128" href="/favicon-128.png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">

  <link rel="preload" href="/fonts/Newsreader-400.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/fonts/InstrumentSans-400.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/fonts/JetBrainsMono-400.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/style.css">

  <meta property="og:type" content="profile">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="yanstd.dev">
  <meta property="og:title" content="{esc(c['og_title'])}">
  <meta property="og:description" content="{esc(c['og_desc'])}">
  <meta property="og:image" content="{BASE}/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc(c['og_alt'])}">
  <meta property="og:locale" content="{c['locale']}">
  <meta property="og:locale:alternate" content="{c['other_locale']}">
  <meta property="profile:username" content="yanstd888">

  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@yanstd88">
  <meta name="twitter:creator" content="@yanstd88">
  <meta name="twitter:title" content="{esc(c['og_title'])}">
  <meta name="twitter:description" content="{esc(c['og_desc'])}">
  <meta name="twitter:image" content="{BASE}/og-image.png">
  <meta name="twitter:image:alt" content="{esc(c['og_alt'])}">

  <script type="application/ld+json">
{json_ld(c, lg)}
  </script>
</head>
<body>
<a class="skip" href="#top">{c['skip']}</a>

<header class="site-head">
  <div class="wrap nav">
    <a class="brand" href="{c['path']}">yanstd<span>.dev</span></a>
    <nav class="navlinks" aria-label="{c['nav_label']}">
{nav}
      <a href="https://github.com/yanstd888">GitHub</a>
      <a class="ext" href="{ll_href}" hreflang="{ll_code}" lang="{ll_code}">{ll_text}</a>
    </nav>
    <button id="fontToggle" class="fonttoggle" type="button" title="{c['font_title']}" aria-label="{c['font_label']}">mono</button>
  </div>
</header>

<main id="top">
  <div class="wrap hero">
    <pre class="glyph" aria-hidden="true">
{GLYPH}</pre>
    <h1>{c['h1']}</h1>
    <p class="lead">{c['lead']}</p>
    <div class="hero-cta">
      <a class="btn btn-primary" href="#{c['projects_id']}">{c['cta1']}</a>
      <a class="btn btn-ghost" href="https://github.com/yanstd888">{c['cta2']}</a>
    </div>
    <p class="loc">{c['loc']}</p>
    <div class="factstrip">
      {strip}
    </div>
  </div>

  <section id="{c['projects_id']}">
    <div class="wrap">
      <h2>{c['projects_h']}</h2>
      <p class="sub">{c['projects_sub']}</p>
      <div class="ledger">

{projects}
      </div>
    </div>
  </section>

  <section id="{c['network_id']}">
    <div class="wrap">
      <h2>{c['network_h']}</h2>
      <p class="sub">{c['network_sub']}</p>
      <div class="net">
        <div>
          <h3>{c['net1_h']}</h3>
          <ul>
{net_list(c['net1'])}
          </ul>
        </div>
        <div>
          <h3>{c['net2_h']}</h3>
          <ul>
{net_list(c['net2'])}
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section id="{c['faq_id']}">
    <div class="wrap">
      <h2>{c['faq_h']}</h2>
      <p class="sub">{c['faq_sub']}</p>
{faq_html}
    </div>
  </section>
</main>

<footer>
  <div class="wrap f-line">
    <span>{c['footer_l']} · {c['updated']}</span>
    <span><a href="https://github.com/yanstd888/yanstd888.github.io">{c['source']}</a> · <a href="https://aiclub.ai.id/">aiclub.ai.id</a></span>
  </div>
</footer>

<script>
  // Font toggle (mono/sans): accessibility preference persisted in localStorage.
  (function () {{
    var btn = document.getElementById('fontToggle');
    if (!btn) return;
    var KEY = 'yanstd-font';
    var LABEL_SANS = {json.dumps(c['font_label_back'], ensure_ascii=False)};
    var LABEL_MONO = {json.dumps(c['font_label'], ensure_ascii=False)};
    function apply(mode) {{
      document.body.classList.toggle('sans', mode === 'sans');
      btn.textContent = mode === 'sans' ? 'sans' : 'mono';
      btn.setAttribute('aria-label', mode === 'sans' ? LABEL_SANS : LABEL_MONO);
    }}
    var saved = null;
    try {{ saved = localStorage.getItem(KEY); }} catch (e) {{}}
    if (saved) apply(saved);
    btn.addEventListener('click', function () {{
      var next = document.body.classList.contains('sans') ? 'mono' : 'sans';
      apply(next);
      try {{ localStorage.setItem(KEY, next); }} catch (e) {{}}
    }});
  }})();
</script>
</body>
</html>
"""


def not_found():
    en, idn = L["en"], L["id"]
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{en['nf_title']}</title>
  <meta name="robots" content="noindex">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
  <link rel="stylesheet" href="/style.css">
</head>
<body>
<main id="top">
  <div class="wrap hero">
    <h1>{en['nf_h']}</h1>
    <p class="lead">{en['nf_p']} <a href="/">{en['nf_a']}</a>.</p>
    <p class="lead" lang="id">{idn['nf_p']} <a href="/id/">{idn['nf_a']}</a>.</p>
  </div>
</main>
</body>
</html>
"""


def sitemap():
    def entry(loc):
        return f"""  <url>
    <loc>{loc}</loc>
    <lastmod>{UPDATED}</lastmod>
    <xhtml:link rel="alternate" hreflang="en" href="{BASE}/"/>
    <xhtml:link rel="alternate" hreflang="id" href="{BASE}/id/"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/"/>
  </url>
"""
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + entry(BASE + "/") + entry(BASE + "/id/") + "</urlset>\n")


def main():
    (ROOT / "id").mkdir(exist_ok=True)
    (ROOT / "index.html").write_text(page("en"), encoding="utf-8")
    (ROOT / "id" / "index.html").write_text(page("id"), encoding="utf-8")
    (ROOT / "404.html").write_text(not_found(), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    print("built: index.html, id/index.html, 404.html, sitemap.xml")


if __name__ == "__main__":
    main()
