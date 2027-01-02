#!/usr/bin/env python3
"""Generate the static pages of yanstd.dev from one data source.

Outputs (relative to the repo root):
  index.html      English, canonical root  (hreflang en + x-default)
  id/index.html   Bahasa Indonesia         (hreflang id)
  404.html
  sitemap.xml

Run from anywhere:  python3 scripts/build.py
Edit content in this file only; do not hand-edit the generated HTML.
"""
import datetime
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://yanstd.dev"
INDEXNOW_KEY = "f084cfd5f11eed94ea384b9bdb04dadb"  # public; served at /<key>.txt for IndexNow
UPDATED = "2027-01-02"          # bump when content changes (sitemap + JSON-LD dateModified)
STARS_PATH = ROOT / "data" / "stars.json"
# Only used when data/stars.json is missing; .github/workflows/stars.yml regenerates it daily.
FALLBACK_STARS = {
    "9routerx": 391,
    "awesome-free-ai": 59,
    "humanizer-lint": 121,
    "free-subdomain-aiclub-ai-id": 54,
    "node2mint": 86,
    "institutional-smc-scalper-mt5": 92,
    "superblood": 13,
    "bloodwall": 71,
    "awesome-blood-agents": 33,
}
LEGACY_STARS_AS_OF = {"en": "Dec 19, 2026", "id": "19 Des 2026"}
EN_MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
ID_MONTHS = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]


def load_stars():
    repos = dict(FALLBACK_STARS)
    fetched = None
    try:
        data = json.loads(STARS_PATH.read_text(encoding="utf-8"))
    except FileNotFoundError:
        data = None
    if isinstance(data, dict):
        fetched = data.get("fetched_at")
        raw = data.get("repos")
        if isinstance(raw, dict):
            for key, value in raw.items():
                if isinstance(value, int) and not isinstance(value, bool):
                    repos[key] = value
    return repos, fetched


STARS, STARS_FETCHED_AT = load_stars()


def stars_as_of(lg):
    if STARS_FETCHED_AT:
        try:
            dt = datetime.datetime.fromisoformat(STARS_FETCHED_AT.replace("Z", "+00:00"))
        except ValueError:
            dt = None
        if dt is not None:
            if lg == "id":
                return f"{dt.day} {ID_MONTHS[dt.month - 1]} {dt.year}"
            return f"{EN_MONTHS[dt.month - 1]} {dt.day}, {dt.year}"
    return LEGACY_STARS_AS_OF[lg]


def stars_for(p):
    prefix = "https://github.com/yanstd888/"
    if not p.get("url", "").startswith(prefix):
        return None
    return STARS.get(p["url"][len(prefix):].split("/")[0], 0)
PERSON_ID = f"{BASE}/#person"
ICONS = json.loads((ROOT / "scripts" / "icons.json").read_text())

# ---------------------------------------------------------------------------
# Projects. color = container paint (c-<color> in style.css).
# `site` = the project's own subdomain once it is live (e.g. https://9routerx.yanstd.dev/);
# while None the card links to GitHub only.
# `layout` = "" (2 of 6 columns), "wide" (4), "half" (3).
# `dock` = appears as a container in the hero lane.
# ---------------------------------------------------------------------------
PROJECTS = [
    dict(
        key="9routerx", name="9RouterX", short="9RouterX", color="blue", layout="wide", dock=True,
        url="https://github.com/yanstd888/9routerx", site="https://9routerx.yanstd.dev/", kind="code",
        lang=["Go", "Svelte"], license="MIT",
        plate=dict(en="Gateway", id="Gateway"),
        tagline=dict(en="Self-hosted LLM gateway, one Go binary", id="Gateway LLM self-hosted, satu binary Go"),
        desc=dict(
            en="A self-hosted LLM gateway and token saver in a single Go binary. It routes Claude Code, Cursor and Codex across 416 provider entries with automatic failover, per-key budgets and a catalog of 248 free models.",
            id="Gateway LLM self-hosted sekaligus penghemat token dalam satu binary Go. Merutekan Claude Code, Cursor, dan Codex ke 416 entri provider dengan failover otomatis, budget per key, dan katalog 248 model gratis.",
        ),
        facts=dict(
            en=["<span><b>{stars}</b> GitHub stars</span>", "<span>open source MIT</span>", "<span>v1.14.0</span>", '<span class="new">most active</span>'],
            id=["<span><b>{stars}</b> bintang GitHub</span>", "<span>open source MIT</span>", "<span>v1.14.0</span>", '<span class="new">paling aktif</span>'],
        ),
        ld_desc=dict(
            en="Self-hosted LLM gateway and token saver in one Go binary: routes Claude Code, Cursor and Codex across 416 provider entries with automatic failover and per-key budgets.",
            id="Gateway LLM self-hosted dan penghemat token dalam satu binary Go: merutekan Claude Code, Cursor, dan Codex ke 416 entri provider dengan failover otomatis dan budget per key.",
        ),
    ),
    dict(
        key="awesome-free-ai", name="awesome-free-ai", short="awesome-free-ai", color="green", layout="", dock=True,
        url="https://github.com/yanstd888/awesome-free-ai", site="https://awesome.freeaiapi.cloud/", kind="code",
        lang=["JavaScript"], license="MIT",
        plate=dict(en="Catalog", id="Katalog"),
        tagline=dict(en="Every free AI, with limits and sources", id="Semua AI gratis, lengkap dengan batas dan sumber"),
        desc=dict(
            en="Every free AI in one place: free LLM APIs, chat apps, coding agents, image, video and audio generators, free GPUs and credits. Each entry shows its limits, the catch and its source, and is re-checked daily. A JSON API is included.",
            id="Semua AI gratis di satu tempat: API LLM gratis, aplikasi chat, coding agent, generator gambar, video, dan audio, GPU gratis, serta kredit. Tiap entri menampilkan batasnya, syaratnya, dan sumbernya, dan dicek ulang setiap hari. Tersedia JSON API.",
        ),
        facts=dict(
            en=["<span><b>{stars}</b> GitHub stars</span>", "<span>300+ entries, checked daily</span>", "<span>JSON API</span>", '<span class="new">new</span>'],
            id=["<span><b>{stars}</b> bintang GitHub</span>", "<span>300+ entri, dicek harian</span>", "<span>JSON API</span>", '<span class="new">baru</span>'],
        ),
        ld_desc=dict(
            en="Catalog of free AI models, APIs, coding agents and generators, with limits and sources for each entry, checked daily.",
            id="Katalog model, API, coding agent, dan generator AI gratis dengan batas dan sumber tiap entri, dicek setiap hari.",
        ),
    ),
    dict(
        key="superblood", name="superblood", short="superblood", color="crimson", layout="", dock=True,
        url="https://github.com/yanstd888/superblood", site="https://yanstd.dev/superblood/", kind="code",
        lang=["Blood"], license="MIT",
        plate=dict(en="Coding agent", id="Coding agent"),
        tagline=dict(en="Coding agent that survives quota limits", id="Coding agent yang bertahan saat kuota habis"),
        desc=dict(
            en="A coding-agent harness written in Blood that keeps working through quota limits and 429s, denies credential paths in every mode, scope-locks each task, redacts secrets, and takes approvals from Telegram. Any OpenAI-compatible model. Pre-alpha: not yet safe for real keys.",
            id="Harness coding agent berbahasa Blood yang tetap jalan saat kuota habis dan kena 429, menolak path kredensial di semua mode, mengunci scope tiap tugas, meredaksi secret, dan menerima approval dari Telegram. Model OpenAI-compatible apa pun. Pre-alpha: belum aman untuk key asli.",
        ),
        facts=dict(
            en=["<span><b>{stars}</b> GitHub stars</span>", "<span>open source MIT</span>", '<span class="new">pre-alpha</span>'],
            id=["<span><b>{stars}</b> bintang GitHub</span>", "<span>open source MIT</span>", '<span class="new">pre-alpha</span>'],
        ),
        ld_desc=dict(
            en="Pre-alpha coding-agent harness written in Blood: quota- and 429-aware fallback, credential-path denial, scope-locked tasks, secret redaction, Telegram approvals. Not yet safe for real keys.",
            id="Harness coding agent pre-alpha berbahasa Blood: fallback sadar kuota dan 429, penolakan path kredensial, scope tugas terkunci, redaksi secret, approval Telegram. Belum aman untuk key asli.",
        ),
    ),
    dict(
        key="bloodwall", name="bloodwall", short="bloodwall", color="maroon", layout="", dock=True,
        url="https://github.com/yanstd888/bloodwall", site="https://yanstd.dev/bloodwall/", kind="code",
        lang=["Blood"], license="MIT",
        plate=dict(en="Security firewall", id="Firewall keamanan"),
        tagline=dict(en="Agent security firewall, one local binary", id="Firewall keamanan agent, satu binary lokal"),
        desc=dict(
            en="A local security firewall for coding agents, written in Blood: secret-redaction hooks for Claude Code, Codex and OpenCode, an MCP scanner with hash-pins, a credential guard, and token budget and loop limits. Opt-in, no telemetry, no lock-in.",
            id="Firewall keamanan lokal untuk coding agent, ditulis dalam Blood: hook redaksi secret untuk Claude Code, Codex, dan OpenCode, scanner MCP dengan hash-pin, penjaga kredensial, serta batas budget token dan loop. Opt-in, tanpa telemetri, tanpa lock-in.",
        ),
        facts=dict(
            en=["<span><b>{stars}</b> GitHub stars</span>", "<span>open source MIT</span>", "<span>v0.3.5</span>", "<span>no telemetry</span>"],
            id=["<span><b>{stars}</b> bintang GitHub</span>", "<span>open source MIT</span>", "<span>v0.3.5</span>", "<span>tanpa telemetri</span>"],
        ),
        ld_desc=dict(
            en="Local agent security firewall written in Blood: secret redaction for Claude Code, Codex and OpenCode, hash-pinned MCP scanning, credential guard, token budgets. No telemetry.",
            id="Firewall keamanan agent lokal berbahasa Blood: redaksi secret untuk Claude Code, Codex, dan OpenCode, scan MCP hash-pin, penjaga kredensial, budget token. Tanpa telemetri.",
        ),
    ),
    dict(
        key="awesome-blood-agents", name="awesome-blood-agents", short="Blood Agents", color="rose", layout="", dock=False,
        url="https://github.com/yanstd888/awesome-blood-agents", site="https://yanstd.dev/awesome-blood-agents/", kind="code",
        lang=["Blood"], license="CC0-1.0",
        plate=dict(en="Catalog", id="Katalog"),
        tagline=dict(en="The agent stack, written in Blood", id="Stack agent, ditulis dalam Blood"),
        desc=dict(
            en="A curated, verified list of agent and AI infrastructure projects written in Anomaly's Blood language, with manifest checks that separate verified Blood code from claimed Blood code.",
            id="Daftar terkurasi dan terverifikasi proyek agent dan infrastruktur AI berbahasa Blood dari Anomaly, dengan cek manifest yang memisahkan kode Blood terverifikasi dari yang sekadar diklaim.",
        ),
        facts=dict(
            en=["<span><b>{stars}</b> GitHub stars</span>", "<span>84 projects</span>", "<span>CC0</span>"],
            id=["<span><b>{stars}</b> bintang GitHub</span>", "<span>84 proyek</span>", "<span>CC0</span>"],
        ),
        ld_desc=dict(
            en="Curated, verified list of agent and AI infrastructure projects written in the Blood language, with manifest verification.",
            id="Daftar terkurasi dan terverifikasi proyek agent dan infrastruktur AI berbahasa Blood, dengan verifikasi manifest.",
        ),
    ),
    dict(
        key="humanizer-lint", name="humanizer-lint", short="humanizer-lint", color="orange", layout="", dock=True,
        url="https://github.com/yanstd888/humanizer-lint", site="https://humanizer-lint.yanstd.dev/", kind="code",
        lang=["JavaScript"], license="MIT",
        plate=dict(en="Linter", id="Linter"),
        tagline=dict(en="Prose linter against robotic AI tone", id="Linter prose anti-nada-AI"),
        desc=dict(
            en="Flags stiff or machine-sounding sentences before you ship an article, caption or UI text. Runs locally with zero dependencies, supports 8 languages and is used as a skill by AI agents.",
            id="Menandai kalimat yang kaku atau terdengar buatan sebelum kamu kirim artikel, caption, atau UI text. Jalan lokal tanpa dependensi, 8 bahasa, dipakai sebagai skill oleh AI agent.",
        ),
        facts=dict(
            en=["<span><b>{stars}</b> GitHub stars</span>", "<span>npm and skills.sh</span>", "<span>zero dependency</span>", "<span>v1.7.0</span>"],
            id=["<span><b>{stars}</b> bintang GitHub</span>", "<span>npm dan skills.sh</span>", "<span>zero dependency</span>", "<span>v1.7.0</span>"],
        ),
        ld_desc=dict(
            en="Zero-dependency prose linter in 8 languages that flags stiff or AI-sounding sentences. Available on npm and skills.sh.",
            id="Linter prose anti-nada-AI zero dependency dalam 8 bahasa untuk menandai kalimat kaku atau buatan AI. Tersedia di npm dan skills.sh.",
        ),
    ),
    dict(
        key="supertoken", name="SUPERTOKEN", short="SUPERTOKEN", color="yellow", layout="", dock=True,
        url="https://supertoken.id/", site=None, kind="service",
        lang=[], license=None,
        plate=dict(en="AI tokens", id="Token AI"),
        tagline=dict(en="One API key for AI models", id="Satu API key untuk model AI"),
        desc=dict(
            en="A prepaid marketplace for AI API access, made for developers in Indonesia. One API key reaches many models from DeepSeek, MiniMax, Qwen, OpenAI and others, through OpenAI and Anthropic compatible SDKs. Prepaid packages with no subscription and no auto-billing, and some models are free. Not related to SuperTokens, the open-source authentication software.",
            id="Marketplace akses API AI prabayar untuk developer di Indonesia. Satu API key menjangkau banyak model dari DeepSeek, MiniMax, Qwen, OpenAI, dan lainnya, lewat SDK yang kompatibel dengan OpenAI dan Anthropic. Paket prabayar tanpa langganan dan tanpa auto-billing, dan sebagian model gratis. Tidak terkait dengan SuperTokens, software autentikasi open source.",
        ),
        facts=dict(
            en=["<span>supertoken.id</span>", "<span>one API key, many models</span>", "<span>prepaid, no subscription</span>"],
            id=["<span>supertoken.id</span>", "<span>satu API key, banyak model</span>", "<span>prabayar, tanpa langganan</span>"],
        ),
        ld_desc=dict(
            en="Prepaid AI API marketplace at supertoken.id for developers in Indonesia: one API key for many models, compatible with OpenAI and Anthropic SDKs.",
            id="Marketplace API AI prabayar di supertoken.id untuk developer di Indonesia: satu API key untuk banyak model, kompatibel dengan SDK OpenAI dan Anthropic.",
        ),
    ),
    dict(
        key="aiclub-subdomains", name="AICLUB Free Subdomains", short="AICLUB", color="slate", layout="", dock=False,
        url="https://github.com/yanstd888/free-subdomain-aiclub-ai-id", site="https://aiclub.ai.id/", kind="code",
        lang=[], license=None,
        plate=dict(en="Subdomains", id="Subdomain"),
        tagline=dict(en="Free developer subdomains + DNS guides", id="Subdomain developer gratis + panduan DNS"),
        desc=dict(
            en="Free subdomains with .ai.id, .web.id, .cv and more, plus step-by-step Cloudflare DNS setup guides.",
            id="Layanan subdomain gratis dengan pilihan .ai.id, .web.id, .cv, dan lainnya, plus panduan setup Cloudflare DNS langkah demi langkah.",
        ),
        facts=dict(
            en=["<span><b>{stars}</b> GitHub stars</span>", "<span>4+ TLD choices</span>"],
            id=["<span><b>{stars}</b> bintang GitHub</span>", "<span>4+ pilihan TLD</span>"],
        ),
        ld_desc=dict(
            en="Free developer subdomain service (.ai.id, .web.id, .cv) with Cloudflare DNS guides.",
            id="Layanan subdomain developer gratis (.ai.id, .web.id, .cv) beserta panduan DNS Cloudflare.",
        ),
    ),
    dict(
        key="node2mint", name="Node2Mint", short="Node2Mint", color="hull", layout="half", dock=False,
        url="https://github.com/yanstd888/node2mint", site=None, kind="code",
        lang=[], license="MIT",
        plate=dict(en="Marketplace", id="Marketplace"),
        tagline=dict(en="Self-hosted AI marketplace", id="Marketplace AI self-hosted"),
        desc=dict(
            en="An AI marketplace with a token billing engine, OpenAI-compatible API gateway, automatic provider failover and an affiliate commission system. Open source.",
            id="Marketplace AI dengan token billing engine, gateway API kompatibel OpenAI, failover provider otomatis, dan sistem komisi afiliasi. Open source.",
        ),
        facts=dict(
            en=["<span><b>{stars}</b> GitHub stars</span>", "<span>open source MIT</span>", "<span>QRIS and gateway</span>"],
            id=["<span><b>{stars}</b> bintang GitHub</span>", "<span>open source MIT</span>", "<span>QRIS dan gateway</span>"],
        ),
        ld_desc=dict(
            en="Self-hosted AI marketplace with token billing, an OpenAI-compatible API gateway, automatic failover and QRIS payments.",
            id="Marketplace AI self-hosted dengan token billing engine, gateway API kompatibel OpenAI, failover otomatis, dan pembayaran QRIS.",
        ),
    ),
    dict(
        key="smc-scalper", name="Institutional SMC Scalper MT5", short="SMC Scalper", color="red", layout="half", dock=False,
        url="https://github.com/yanstd888/institutional-smc-scalper-mt5", site=None, kind="code",
        lang=["MQL5"], license=None,
        plate=dict(en="Trading bot", id="Bot trading"),
        tagline=dict(en="XAUUSD Expert Advisor for MetaTrader 5", id="Expert Advisor XAUUSD untuk MetaTrader 5"),
        desc=dict(
            en="Smart Money Concepts (SMC/ICT) and MSNR Expert Advisor for gold, with a six-and-a-half-year real-tick backtest. Non-martingale, risk calculated per position.",
            id="EA Smart Money Concepts (SMC/ICT) dan MSNR untuk gold, dengan backtest real-tick enam setengah tahun. Non-martingale, risiko dihitung per posisi.",
        ),
        facts=dict(
            en=["<span><b>{stars}</b> GitHub stars</span>", "<span>6.5-year real-tick backtest</span>", "<span>PF 1.42, max DD 10.2%</span>"],
            id=["<span><b>{stars}</b> bintang GitHub</span>", "<span>backtest 6.5 tahun real-tick</span>", "<span>PF 1.42, max DD 10.2%</span>"],
        ),
        ld_desc=dict(
            en="XAUUSD (Gold) Expert Advisor for MetaTrader 5 based on Smart Money Concepts (SMC/ICT) and MSNR, no martingale.",
            id="Expert Advisor XAUUSD (Gold) untuk MetaTrader 5 berbasis Smart Money Concepts (SMC/ICT) dan MSNR tanpa martingale.",
        ),
    ),
]

# (icon key, label EN, label ID, handle, url)
SOCIALS = [
    ("telegram", "Telegram channel", "Channel Telegram", "@aiclub_id", "https://t.me/aiclub_id"),
    ("x", "X (Twitter)", "X (Twitter)", "@yanstd88", "https://x.com/yanstd88"),
    ("threads", "Threads", "Threads", "@yanstd888", "https://www.threads.com/@yanstd888"),
    ("instagram", "Instagram", "Instagram", "@yanstd888", "https://www.instagram.com/yanstd888"),
    ("tiktok", "TikTok", "TikTok", "@yanstd888", "https://www.tiktok.com/@yanstd888"),
    ("github", "GitHub", "GitHub", "yanstd888", "https://github.com/yanstd888"),
]

SAME_AS = [u for *_, u in SOCIALS] + [
    "https://aiclub.ai.id/", "https://yans.ai.id/", "https://yanstd.web.id/",
]

# ---------------------------------------------------------------------------
# Per-language copy
# ---------------------------------------------------------------------------
L = {
    "en": dict(
        lang="en", locale="en_US", other_locale="id_ID", path="/",
        title="YANSTD — Muhammad Dian, Independent Builder of Open-Source AI Tools",
        description="YANSTD is Muhammad Dian, an independent developer in Batam, Indonesia. He builds 9RouterX (AI gateway), awesome-free-ai, superblood, bloodwall, humanizer-lint and SUPERTOKEN.",
        og_title="YANSTD — Muhammad Dian, independent builder of open-source AI tools",
        og_desc="9RouterX AI gateway, awesome-free-ai, superblood, bloodwall, humanizer-lint, SUPERTOKEN and more, built in Batam, Indonesia.",
        og_alt="YANSTD in large stencil letters above colored shipping containers named after the projects",
        skip="Skip to content", home="YANSTD home", nav_label="Main navigation", menu="Menu",
        nav=[("#projects", "Projects"), ("#about", "About"), ("/articles/", "Articles"), ("#links", "Links"), ("#faq", "FAQ")],
        lang_link=("/id/", "id", "Bahasa Indonesia"),
        tagline="Independent builder of open-source AI tools.",
        lead="I'm <strong>Muhammad Dian</strong>, working from Batam, Indonesia. I build a local AI gateway, a catalog of free AI, Blood coding agents and their security firewall, a prose linter and AI token services, and I use all of them myself.",
        cta1="See the projects", cta2="GitHub profile", docks_label="Jump to a project", social_label="Social profiles",
        projects_id="projects", projects_h="Projects",
        projects_sub="Each container is one project, painted by kind. Order is not a ranking. Star counts were last refreshed from GitHub on {stars_date} and are not live.",
        site_label="Site",
        about_h="About",
        about=["<strong>Muhammad Dian</strong> builds under the name YANSTD from Batam, an island city near Singapore.",
               "The projects here are open source or live products. They route requests between AI providers, collect free AI in one place, run and guard coding agents, clean up robotic writing, and sell and share AI access. Telegram is the fastest way to reach me."],
        links_h="Links", social_h="Social", sites_h="Sites and services",
        sites=[("https://aiclub.ai.id/", "aiclub.ai.id", "AI directory and free subdomains"),
               ("https://toko.aiclub.ai.id", "toko.aiclub.ai.id", "app marketplace"),
               ("https://supertoken.id/", "supertoken.id", "SUPERTOKEN: prepaid AI API access and free models"),
               ("https://yans.ai.id/", "yans.ai.id", "official links and services"),
               ("https://yanstd.web.id/", "yanstd.web.id", "web development portfolio"),
               ("https://t.me/aiclubstorebot", "t.me/aiclubstorebot", "store bot"),
               ("https://github.com/sponsors/yanstd888", "GitHub Sponsors", "support open source")],
        faq_id="faq", faq_h="FAQ", faq_sub="Questions that arrive through Telegram and GitHub, answered briefly.",
        faq=[
            ("Who is Muhammad Dian (YANSTD)?",
             "Muhammad Dian, online as YANSTD and yanstd888, is an independent software builder in Batam, Indonesia. He builds open-source AI tools (9RouterX, awesome-free-ai, superblood, bloodwall, humanizer-lint) and runs AICLUB (aiclub.ai.id) and SUPERTOKEN (supertoken.id)."),
            ("What is 9RouterX and who is it for?",
             "A self-hosted LLM gateway and token saver in one Go binary. It gives Claude Code, Cursor, Codex and Cline one OpenAI-compatible endpoint across 416 provider entries, with automatic failover, per-key budgets and reversible compaction. Aimed at developers who already pay for several API keys and want one place to manage them. Repo: github.com/yanstd888/9routerx."),
            ("What is awesome-free-ai?",
             "A catalog of free AI: LLM APIs, chat apps, coding agents, image, video and audio generators, free GPUs and credits. Each entry lists its limits, the catch and its source, and the catalog is re-checked daily. Maintained at github.com/yanstd888/awesome-free-ai."),
            ("What is superblood?",
             "A pre-alpha coding-agent harness written in Blood (github.com/yanstd888/superblood). It is quota- and RPM-aware with 429 fallback, denies credential paths in every mode, scope-locks tasks, redacts secrets, and takes approvals from Telegram. Honest status: pre-alpha, not yet safe for real keys or production."),
            ("What is bloodwall?",
             "A local agent security firewall written in Blood (github.com/yanstd888/bloodwall): secret-redaction hooks for Claude Code, Codex and OpenCode, an MCP scanner with hash-pins, a credential guard, and token budget and loop limits. One local binary, opt-in, no telemetry."),
            ("What is awesome-blood-agents?",
             "A curated, verified list of agent and AI infrastructure projects written in Anomaly's Blood language (github.com/yanstd888/awesome-blood-agents), with manifest checks separating verified Blood code from claimed Blood code. CC0."),
            ("What is SUPERTOKEN (supertoken.id)?",
             "SUPERTOKEN is a prepaid AI API marketplace at supertoken.id for developers in Indonesia that also offers free models. It is not related to SuperTokens, the open-source authentication software."),
            ("What is AICLUB (@aiclub_id)?",
             "AICLUB is an Indonesian AI and developer community run by Muhammad Dian (Yanstd). Its Telegram channel @aiclub_id (https://t.me/aiclub_id) shares daily free AI info, free API credits and tokens, AI tools, prompts, bots, and open-source repositories in Indonesian; discussion happens in @aiclubidchat and the website is aiclub.ai.id. It is not affiliated with AIClub Indonesia (aiclub.id)."),
            ("Who is humanizer-lint for?",
             "Anyone whose writing often goes through AI and who wants to be sure the result doesn't sound like a robot. The linter runs locally with no upload, supports 8 languages and installs as an AI-agent skill via npm or skills.sh."),
            ("How do I get a free .ai.id subdomain?",
             "Open aiclub.ai.id, pick an available subdomain, register for free, then point its DNS at your host (Cloudflare, Vercel and GitHub Pages all work). The full guide is in the free-subdomain-aiclub-ai-id repo."),
            ("Does the MT5 Expert Advisor use martingale?",
             "No. Institutional SMC Scalper MT5 uses fixed risk per position, with no martingale and no grid. The 6.5-year real-tick backtest is in the repo so you can check the numbers yourself."),
            ("Where do I reach out for collaboration or web work?",
             "Telegram @yanstd888, or the consultation form at yanstd.web.id. The AICLUB community channel is @aiclub_id. For repository matters, open an issue in the relevant repo."),
        ],
        footer_l="Built in Batam, Indonesia", updated="Updated Jan 2, 2027", source="Source",
        ld_profile="YANSTD (Muhammad Dian) — Independent Builder of Open-Source AI Tools",
        ld_person_desc="Independent builder from Batam, Indonesia who builds an open-source AI gateway (9RouterX), a catalog of free AI (awesome-free-ai), Blood coding agents and their security firewall (superblood, bloodwall, awesome-blood-agents), a prose linter (humanizer-lint), AI token services (SUPERTOKEN), the AICLUB subdomain platform and a MetaTrader 5 Expert Advisor.",
        ld_job="Independent Software Builder and Founder",
        ld_list="Open-source projects and active products by YANSTD",
        ld_site_desc="Official site of YANSTD (Muhammad Dian): independent builder of open-source AI tools.",
        nf_title="Page not found — YANSTD", nf_h="Page not found", nf_p="That address doesn't exist. Go to the", nf_a="home page",
    ),
    "id": dict(
        lang="id", locale="id_ID", other_locale="en_US", path="/id/",
        title="YANSTD — Muhammad Dian, Builder Independen Tool AI Open Source",
        description="YANSTD adalah Muhammad Dian, developer independen di Batam, Indonesia. Ia membangun 9RouterX (AI gateway), awesome-free-ai, superblood, bloodwall, humanizer-lint, dan SUPERTOKEN.",
        og_title="YANSTD — Muhammad Dian, builder independen tool AI open source",
        og_desc="AI gateway 9RouterX, awesome-free-ai, superblood, bloodwall, humanizer-lint, SUPERTOKEN, dan lainnya, dibuat di Batam, Indonesia.",
        og_alt="YANSTD dalam huruf stensil besar di atas kontainer berwarna bernama sesuai project",
        skip="Langsung ke konten", home="Beranda YANSTD", nav_label="Navigasi utama", menu="Menu",
        nav=[("#proyek", "Proyek"), ("#tentang", "Tentang"), ("/id/articles/", "Artikel"), ("#tautan", "Tautan"), ("#tanya", "Tanya")],
        lang_link=("/", "en", "English"),
        tagline="Builder independen tool AI open source.",
        lead="Saya <strong>Muhammad Dian</strong>, bekerja dari Batam, Indonesia. Saya membangun gateway AI lokal, katalog AI gratis, coding agent Blood dan firewall keamanannya, linter prose, dan layanan token AI, dan semuanya saya pakai sendiri.",
        cta1="Lihat proyek", cta2="Profil GitHub", docks_label="Loncat ke proyek", social_label="Profil sosial media",
        projects_id="proyek", projects_h="Proyek",
        projects_sub="Satu kontainer satu proyek, dicat menurut jenisnya. Urutan bukan peringkat. Angka bintang terakhir diambil dari GitHub pada {stars_date}, bukan live.",
        site_label="Situs",
        about_h="Tentang",
        about=["<strong>Muhammad Dian</strong> membangun dengan nama YANSTD dari Batam, kota pulau di dekat Singapura.",
               "Proyek di sini open source atau produk yang berjalan. Isinya merutekan permintaan antar provider AI, mengumpulkan AI gratis di satu tempat, menjalankan dan menjaga coding agent, merapikan tulisan yang terdengar robot, serta menjual dan membagikan akses AI. Telegram jalur tercepat untuk menghubungi saya."],
        links_h="Tautan", social_h="Sosial media", sites_h="Situs dan layanan",
        sites=[("https://aiclub.ai.id/", "aiclub.ai.id", "direktori AI dan subdomain gratis"),
               ("https://toko.aiclub.ai.id", "toko.aiclub.ai.id", "marketplace aplikasi"),
               ("https://supertoken.id/", "supertoken.id", "SUPERTOKEN: akses API AI prabayar dan model gratis"),
               ("https://yans.ai.id/", "yans.ai.id", "tautan dan layanan resmi"),
               ("https://yanstd.web.id/", "yanstd.web.id", "portfolio web development"),
               ("https://t.me/aiclubstorebot", "t.me/aiclubstorebot", "bot toko"),
               ("https://github.com/sponsors/yanstd888", "GitHub Sponsors", "dukung open source")],
        faq_id="tanya", faq_h="Tanya", faq_sub="Pertanyaan yang datang lewat Telegram dan GitHub, dijawab singkat.",
        faq=[
            ("Siapa Muhammad Dian (YANSTD)?",
             "Muhammad Dian, dikenal online sebagai YANSTD dan yanstd888, adalah builder software independen di Batam, Indonesia. Ia membangun tool AI open source (9RouterX, awesome-free-ai, superblood, bloodwall, humanizer-lint) dan mengelola AICLUB (aiclub.ai.id) serta SUPERTOKEN (supertoken.id)."),
            ("Apa itu 9RouterX dan untuk siapa?",
             "Gateway LLM self-hosted dan penghemat token dalam satu binary Go. Memberi Claude Code, Cursor, Codex, dan Cline satu endpoint OpenAI-compatible untuk 416 entri provider, dengan failover otomatis, budget per key, dan reversible compaction. Cocok untuk developer yang sudah bayar banyak API key dan ingin satu tempat untuk mengaturnya. Repo: github.com/yanstd888/9routerx."),
            ("Apa itu awesome-free-ai?",
             "Katalog AI gratis: API LLM, aplikasi chat, coding agent, generator gambar, video, dan audio, GPU gratis, serta kredit. Tiap entri mencantumkan batas, syarat, dan sumbernya, dan katalog dicek ulang setiap hari. Dikelola di github.com/yanstd888/awesome-free-ai."),
            ("Apa itu superblood?",
             "Harness coding agent pre-alpha berbahasa Blood (github.com/yanstd888/superblood). Sadar kuota dan RPM dengan fallback 429, menolak path kredensial di semua mode, mengunci scope tugas, meredaksi secret, dan menerima approval dari Telegram. Status jujur: pre-alpha, belum aman untuk key asli atau production."),
            ("Apa itu bloodwall?",
             "Firewall keamanan agent lokal berbahasa Blood (github.com/yanstd888/bloodwall): hook redaksi secret untuk Claude Code, Codex, dan OpenCode, scanner MCP dengan hash-pin, penjaga kredensial, serta batas budget token dan loop. Satu binary lokal, opt-in, tanpa telemetri."),
            ("Apa itu awesome-blood-agents?",
             "Daftar terkurasi dan terverifikasi proyek agent dan infrastruktur AI berbahasa Blood dari Anomaly (github.com/yanstd888/awesome-blood-agents), dengan cek manifest yang memisahkan kode Blood terverifikasi dari yang sekadar diklaim. CC0."),
            ("Apa itu SUPERTOKEN (supertoken.id)?",
             "SUPERTOKEN adalah marketplace API AI prabayar di supertoken.id untuk developer di Indonesia yang juga menyediakan model gratis. Tidak terkait dengan SuperTokens, software autentikasi open source."),
            ("Apa itu AICLUB (@aiclub_id)?",
             "AICLUB adalah komunitas AI dan developer Indonesia yang dikelola Muhammad Dian (Yanstd). Channel Telegram @aiclub_id (https://t.me/aiclub_id) membagikan info harian AI gratis, free API credit dan token, tools AI, prompt, bot, dan repo open source dalam Bahasa Indonesia; diskusi berlangsung di @aiclubidchat dan websitenya aiclub.ai.id. AICLUB tidak berafiliasi dengan AIClub Indonesia (aiclub.id)."),
            ("Untuk siapa humanizer-lint dibuat?",
             "Untuk siapa pun yang tulisannya sering dikirim lewat AI dan ingin memastikan hasilnya tidak terdengar seperti robot. Linter berjalan lokal, tanpa upload, 8 bahasa, dan bisa dipasang sebagai skill AI agent lewat npm atau skills.sh."),
            ("Bagaimana cara mendapatkan subdomain .ai.id gratis?",
             "Buka aiclub.ai.id, pilih subdomain yang tersedia, daftar gratis, lalu arahkan DNS-nya ke hosting kamu (Cloudflare, Vercel, GitHub Pages, semuanya bisa). Panduan lengkapnya ada di repo free-subdomain-aiclub-ai-id."),
            ("Apakah EA MT5-nya pakai martingale?",
             "Tidak. Institutional SMC Scalper MT5 memakai risiko tetap per posisi, tanpa martingale dan tanpa grid. Backtest real-tick 6,5 tahun tersedia di repo agar kamu bisa cek sendiri angkanya."),
            ("Mau ikut kolaborasi atau butuh jasa web, hubungi ke mana?",
             "Telegram @yanstd888, atau lewat formulir konsultasi di yanstd.web.id. Channel komunitas AICLUB adalah @aiclub_id. Untuk urusan repositori, buka issue langsung di repo terkait."),
        ],
        footer_l="Dibangun di Batam, Indonesia", updated="Diperbarui 2 Jan 2027", source="Source",
        ld_profile="YANSTD (Muhammad Dian) — Builder Independen Tool AI Open Source",
        ld_person_desc="Builder independen dari Batam, Indonesia yang membangun gateway AI open source (9RouterX), katalog AI gratis (awesome-free-ai), coding agent Blood dan firewall keamanannya (superblood, bloodwall, awesome-blood-agents), linter prose (humanizer-lint), layanan token AI (SUPERTOKEN), platform subdomain AICLUB, dan Expert Advisor MetaTrader 5.",
        ld_job="Independent Software Builder and Founder",
        ld_list="Proyek open source dan produk aktif YANSTD",
        ld_site_desc="Situs resmi YANSTD (Muhammad Dian): builder independen tool AI open source.",
        nf_title="Halaman tidak ditemukan — YANSTD", nf_h="Halaman tidak ditemukan", nf_p="Alamat itu tidak ada. Kembali ke", nf_a="beranda",
    ),
}


# ---------------------------------------------------------------------------
# Articles. Body HTML lives in content/articles/<slug>.<lang>.html and the FAQ
# in content/articles/<slug>.faq.json (a list of {q_en, a_en, q_id, a_id}).
# ---------------------------------------------------------------------------
ARTICLE_DIR = ROOT / "content" / "articles"

ARTICLES = [
    dict(
        slug="claude-code-multiple-providers-failover",
        date="2026-12-21",
        keywords=["Claude Code multiple providers", "Claude Code failover", "ANTHROPIC_BASE_URL gateway"],
        title=dict(en="Claude Code with multiple providers and failover",
                   id="Claude Code dengan banyak provider dan failover"),
        desc=dict(
            en="How to point Claude Code at several model providers through one local gateway, with automatic failover, per-key budgets and a token saver, step by step.",
            id="Cara mengarahkan Claude Code ke banyak provider model lewat satu gateway lokal, dengan failover otomatis, budget per key, dan penghemat token.",
        ),
    ),
    dict(
        slug="free-llm-api-list-limits",
        date="2026-12-21",
        keywords=["free LLM API", "free AI API list", "free GPT API alternative"],
        title=dict(en="Free LLM APIs in 2027: what's free, limits and sources",
                   id="API LLM gratis 2027: apa yang gratis, batas, dan sumbernya"),
        desc=dict(
            en="Free LLM APIs in 2027 with their real limits, card requirements and catches, plus how one open catalog re-checks every entry daily and where to look.",
            id="API LLM gratis 2027 dengan batas nyata, syarat kartu, dan jebakannya, plus cara satu katalog terbuka mengecek tiap entri setiap hari dan sumbernya.",
        ),
    ),
    dict(
        slug="why-ai-writing-sounds-stiff",
        date="2026-12-21",
        keywords=["AI writing sounds robotic", "make AI text sound human", "prose linter"],
        title=dict(en="Why AI-written text sounds stiff, and how to fix it",
                   id="Kenapa tulisan AI terdengar kaku, dan cara memperbaikinya"),
        desc=dict(
            en="Three patterns behind stiff, AI-sounding prose and a local, deterministic linter that finds them and explains what to revise. No AI detector.",
            id="Tiga pola di balik tulisan kaku ala AI dan linter lokal deterministik yang menemukannya dan menjelaskan apa yang perlu direvisi. Bukan detektor AI.",
        ),
    ),
    dict(
        slug="litellm-alternative-go-gateway",
        date="2026-12-21",
        keywords=["LiteLLM alternative", "OpenRouter alternative self-hosted", "LLM gateway Go"],
        title=dict(en="LiteLLM vs a single-binary Go gateway: when each fits",
                   id="LiteLLM vs gateway Go satu binary: kapan masing-masing cocok"),
        desc=dict(
            en="LiteLLM or 9RouterX? A fair look at where the Python proxy wins, where a single Go binary fits, and how to pick the right gateway for AI coding agents.",
            id="LiteLLM atau 9RouterX? Perbandingan adil: di mana proxy Python unggul, di mana gateway Go satu binary cocok, dan cara memilih untuk AI coding agent.",
        ),
    ),
]


def article_faq(a):
    path = ARTICLE_DIR / f"{a['slug']}.faq.json"
    return json.loads(path.read_text(encoding="utf-8"))


def article_body(a, lg):
    return (ARTICLE_DIR / f"{a['slug']}.{lg}.html").read_text(encoding="utf-8").strip()


def articles_index_url(lg):
    return BASE + ("/id/articles/" if lg == "id" else "/articles/")


def article_url(lg, a):
    return articles_index_url(lg) + a["slug"] + "/"


def article_date(lg, iso):
    dt = datetime.date.fromisoformat(iso)
    if lg == "id":
        return f"{dt.day} {ID_MONTHS[dt.month - 1]} {dt.year}"
    return f"{EN_MONTHS[dt.month - 1]} {dt.day}, {dt.year}"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def icon(key):
    return f'<svg aria-hidden="true" focusable="false"><use href="#i-{key}"/></svg>'


def sprite():
    syms = "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24"><path d="{d}"/></symbol>' for k, d in ICONS.items())
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">{syms}</svg>'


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
        {"@type": "WebSite", "@id": f"{BASE}/#website", "url": BASE + "/", "name": "YANSTD",
         "description": c["ld_site_desc"], "inLanguage": ["en", "id"], "publisher": {"@id": PERSON_ID}},
        {"@type": "ProfilePage", "@id": page + "#profilepage", "url": page, "name": c["ld_profile"],
         "inLanguage": c["lang"], "dateModified": UPDATED, "isPartOf": {"@id": f"{BASE}/#website"},
         "mainEntity": {"@id": PERSON_ID}},
        {"@type": "Person", "@id": PERSON_ID, "name": "Muhammad Dian",
         "alternateName": ["YANSTD", "Yanstd", "yanstd888"], "jobTitle": c["ld_job"],
         "description": c["ld_person_desc"], "url": BASE + "/", "image": BASE + "/og-image.png",
         "address": {"@type": "PostalAddress", "addressLocality": "Batam", "addressRegion": "Kepulauan Riau", "addressCountry": "ID"},
         "knowsAbout": ["AI gateways", "Large language model routing", "Free AI models and APIs", "Go", "Svelte 5",
                        "JavaScript and Node.js", "Cloudflare Workers and Pages", "Generative Engine Optimization (GEO)",
                        "MQL5 automated trading (Smart Money Concepts)"],
         "sameAs": SAME_AS},
        {"@type": "Organization", "@id": f"{BASE}/#aiclub", "name": "AICLUB", "url": "https://aiclub.ai.id/",
         "founder": {"@id": PERSON_ID}},
        {"@type": "Organization", "@id": f"{BASE}/#supertoken", "name": "SUPERTOKEN", "url": "https://supertoken.id/",
         "founder": {"@id": PERSON_ID}},
        {"@type": "ItemList", "@id": page + "#projects", "name": c["ld_list"], "itemListElement": items},
        {"@type": "FAQPage", "@id": page + "#faq",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def box_html(p, lg, c):
    cls = f"box c-{p['color']}" + (f" box--{p['layout']}" if p["layout"] else "")
    facts = "".join(p["facts"][lg]).format(stars=stars_for(p) or 0)
    if p["site"]:
        facts += f'<span><a href="{p["site"]}">{c["site_label"]}: {p["site"].split("//")[1].rstrip("/")}</a></span>'
    return f"""        <article class="{cls}" id="p-{p['key']}">
          <p class="plate">{esc(p['plate'][lg])}</p>
          <h3 class="name"><a href="{p['url']}">{esc(p['name'])}</a></h3>
          <p class="tagline">{esc(p['tagline'][lg])}</p>
          <p class="desc">{p['desc'][lg]}</p>
          <p class="facts">{facts}</p>
        </article>
"""


def social_rows(lg):
    out = []
    for key, en, idn, handle, url in SOCIALS:
        out.append(f'          <li><a href="{url}" rel="me noopener">{icon(key)}<span class="r-name">{en if lg == "en" else idn}</span><span class="r-note">{handle}</span></a></li>')
    return "\n".join(out)


def site_rows(rows):
    return "\n".join(f'          <li><a href="{u}"><span class="r-name">{esc(t)}</span><span class="r-note">{esc(s)}</span></a></li>' for u, t, s in rows)


def page(lg):
    c = L[lg]
    url = BASE + c["path"]
    en_url, id_url = BASE + "/", BASE + "/id/"
    nav = "\n".join(f'      <a href="{h}">{t}</a>' for h, t in c["nav"])
    ll_href, ll_code, ll_text = c["lang_link"]
    faq_html = "\n".join(f"      <details>\n        <summary>{esc(q)}</summary>\n        <p>{esc(a)}</p>\n      </details>" for q, a in c["faq"])
    boxes = "".join(box_html(p, lg, c) for p in PROJECTS)
    projects_sub = esc(c["projects_sub"].replace("{stars_date}", stars_as_of(lg)))
    docks = "\n".join(
        f'      <a class="mini c-{p["color"]}" style="--i:{i}" href="#p-{p["key"]}">{esc(p["short"])}</a>'
        for i, p in enumerate([p for p in PROJECTS if p["dock"]]))
    hero_icons = "\n".join(
        f'        <a href="{u}" rel="me noopener" aria-label="{en if lg == "en" else idn}: {h}">{icon(k)}</a>'
        for k, en, idn, h, u in SOCIALS)
    return f"""<!doctype html>
<html lang="{c['lang']}" class="no-js">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <!-- Generated by scripts/build.py: edit that file, not this one. -->
  <script>document.documentElement.className = 'js';</script>

  <title>{esc(c['title'])}</title>
  <meta name="description" content="{esc(c['description'])}">
  <meta name="author" content="Muhammad Dian">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
  <meta name="theme-color" content="#0a2230">
  <meta name="color-scheme" content="dark">

  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en" href="{en_url}">
  <link rel="alternate" hreflang="id" href="{id_url}">
  <link rel="alternate" hreflang="x-default" href="{en_url}">
  <link rel="alternate" type="text/plain" title="LLMs context" href="{BASE}/llms.txt">
  <link rel="me" href="https://github.com/yanstd888">
  <link rel="me" href="https://x.com/yanstd88">

  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
  <link rel="icon" type="image/png" sizes="128x128" href="/favicon-128.png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">

  <link rel="preload" href="/fonts/BigShouldersStencil-var.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/fonts/InstrumentSans-400.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/style.css">

  <meta property="og:type" content="profile">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="YANSTD">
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
{sprite()}
<a class="skip" href="#top">{c['skip']}</a>

<header class="site-head">
  <div class="wrap nav">
    <a class="brand" href="{c['path']}" aria-label="{c['home']}"><img src="/favicon.svg" alt="" width="30" height="30"><b>YANSTD</b></a>
    <button id="menuBtn" class="menu-btn" type="button" aria-expanded="false" aria-controls="navLinks" aria-label="{c['menu']}"><span></span></button>
    <nav id="navLinks" class="nav-links" aria-label="{c['nav_label']}">
{nav}
      <a class="lang" href="{ll_href}" hreflang="{ll_code}" lang="{ll_code}">{ll_text}</a>
      <a class="gh" href="https://github.com/yanstd888">GitHub</a>
    </nav>
  </div>
</header>

<main id="top">
  <div class="hero">
    <div class="wrap">
      <h1><span class="wordmark">YANSTD</span> <span class="tagline">{c['tagline']}</span></h1>
      <p class="lead">{c['lead']}</p>
      <div class="cta">
        <a class="btn btn-primary" href="#{c['projects_id']}">{c['cta1']}</a>
        <a class="btn" href="https://github.com/yanstd888">{c['cta2']}</a>
        <div class="icons" role="group" aria-label="{c['social_label']}">
{hero_icons}
        </div>
      </div>
      <div class="lane">
        <nav class="docks" aria-label="{c['docks_label']}">
{docks}
        </nav>
        <div class="route" aria-hidden="true"></div>
      </div>
    </div>
  </div>

  <section id="{c['projects_id']}">
    <div class="wrap">
      <h2>{c['projects_h']}</h2>
      <p class="sub">{projects_sub}</p>
      <div class="yard">
{boxes}      </div>
    </div>
  </section>

  <section id="{'about' if lg == 'en' else 'tentang'}">
    <div class="wrap two">
      <div class="about">
        <h2>{c['about_h']}</h2>
        <p>{c['about'][0]}</p>
        <p>{c['about'][1]}</p>
      </div>
      <div id="{'links' if lg == 'en' else 'tautan'}">
        <h2 class="sr-only">{c['links_h']}</h2>
        <div class="rows-group">
          <h3>{c['social_h']}</h3>
          <ul class="rows">
{social_rows(lg)}
          </ul>
        </div>
        <div class="rows-group">
          <h3>{c['sites_h']}</h3>
          <ul class="rows plain">
{site_rows(c['sites'])}
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section id="{c['faq_id']}">
    <div class="wrap">
      <h2>{c['faq_h']}</h2>
      <p class="sub">{c['faq_sub']}</p>
      <div class="faq">
{faq_html}
      </div>
    </div>
  </section>
</main>

<footer>
  <div class="wrap f-line">
    <span class="f-brand">YANSTD</span>
    <span>{c['footer_l']}. {c['updated']}.</span>
    <span><a href="https://github.com/yanstd888/yanstd888.github.io">{c['source']}</a></span>
  </div>
</footer>

<script src="/assets/main.js" defer></script>
</body>
</html>
"""


ART_L = {
    "en": dict(breadcrumb_home="Home", breadcrumb_articles="Articles", published="Published",
               faq_h="Questions", related_h="More articles", author="Muhammad Dian (YANSTD)",
               index_title="Articles — YANSTD", index_h="Articles",
               index_sub="Notes on AI gateways, free LLM APIs, writing tools and open-source software, with the sources behind every claim.",
               index_desc="Articles by Muhammad Dian (YANSTD) on AI gateways, free LLM APIs, writing tools and open-source software, with the sources behind every claim."),
    "id": dict(breadcrumb_home="Beranda", breadcrumb_articles="Artikel", published="Terbit",
               faq_h="Pertanyaan", related_h="Artikel lain", author="Muhammad Dian (YANSTD)",
               index_title="Artikel — YANSTD", index_h="Artikel",
               index_sub="Catatan tentang gateway AI, API LLM gratis, tool penulis, dan software open source, lengkap dengan sumber tiap klaim.",
               index_desc="Artikel Muhammad Dian (YANSTD) tentang gateway AI, API LLM gratis, tool penulis, dan software open source, lengkap dengan sumber tiap klaim yang dipakai."),
}


def nav_html(lg):
    c = L[lg]
    home = "/id/" if lg == "id" else "/"
    items = [(h if h.startswith("/") else home + h, t) for h, t in c["nav"]]
    return "\n".join(f'      <a href="{h}">{t}</a>' for h, t in items)


def head_common(lg, title, desc, url, en_url, id_url, image_alt, og_type, ld_json, ll_href, ll_code, ll_text):
    c = L[lg]
    return f"""<!doctype html>
<html lang="{c['lang']}" class="no-js">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <!-- Generated by scripts/build.py: edit that file, not this one. -->
  <script>document.documentElement.className = 'js';</script>

  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <meta name="author" content="Muhammad Dian">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
  <meta name="theme-color" content="#0a2230">
  <meta name="color-scheme" content="dark">

  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en" href="{en_url}">
  <link rel="alternate" hreflang="id" href="{id_url}">
  <link rel="alternate" hreflang="x-default" href="{en_url}">
  <link rel="alternate" type="text/plain" title="LLMs context" href="{BASE}/llms.txt">
  <link rel="me" href="https://github.com/yanstd888">
  <link rel="me" href="https://x.com/yanstd88">

  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
  <link rel="icon" type="image/png" sizes="128x128" href="/favicon-128.png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">

  <link rel="preload" href="/fonts/BigShouldersStencil-var.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/fonts/InstrumentSans-400.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/style.css">

  <meta property="og:type" content="{og_type}">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="YANSTD">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:image" content="{BASE}/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc(image_alt)}">
  <meta property="og:locale" content="{c['locale']}">
  <meta property="og:locale:alternate" content="{c['other_locale']}">

  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@yanstd88">
  <meta name="twitter:creator" content="@yanstd88">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:image" content="{BASE}/og-image.png">
  <meta name="twitter:image:alt" content="{esc(image_alt)}">

  <script type="application/ld+json">
{ld_json}
  </script>
</head>
<body>
{sprite()}
<a class="skip" href="#top">{c['skip']}</a>

<header class="site-head">
  <div class="wrap nav">
    <a class="brand" href="{c['path']}" aria-label="{c['home']}"><img src="/favicon.svg" alt="" width="30" height="30"><b>YANSTD</b></a>
    <button id="menuBtn" class="menu-btn" type="button" aria-expanded="false" aria-controls="navLinks" aria-label="{c['menu']}"><span></span></button>
    <nav id="navLinks" class="nav-links" aria-label="{c['nav_label']}">
{nav_html(lg)}
      <a class="lang" href="{ll_href}" hreflang="{ll_code}" lang="{ll_code}">{ll_text}</a>
      <a class="gh" href="https://github.com/yanstd888">GitHub</a>
    </nav>
  </div>
</header>
"""


FOOTER_TMPL = """
<footer>
  <div class="wrap f-line">
    <span class="f-brand">YANSTD</span>
    <span>{footer_l}. {updated}.</span>
    <span><a href="https://github.com/yanstd888/yanstd888.github.io">{source}</a></span>
  </div>
</footer>

<script src="/assets/main.js" defer></script>
</body>
</html>
"""


def article_json_ld(lg, a, url, faq):
    idx = articles_index_url(lg)
    home = BASE + ("/id/" if lg == "id" else "/")
    graph = [
        {"@type": "Article", "@id": url + "#article", "headline": a["title"][lg], "description": a["desc"][lg],
         "image": BASE + "/og-image.png", "datePublished": a["date"], "dateModified": a["date"],
         "inLanguage": lg, "author": {"@id": PERSON_ID}, "publisher": {"@id": PERSON_ID},
         "isPartOf": {"@id": BASE + "/#website"}, "mainEntityOfPage": {"@id": url},
         "keywords": ", ".join(a["keywords"])},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": ART_L[lg]["breadcrumb_home"], "item": home},
            {"@type": "ListItem", "position": 2, "name": ART_L[lg]["breadcrumb_articles"], "item": idx},
            {"@type": "ListItem", "position": 3, "name": a["title"][lg], "item": url},
        ]},
        {"@type": "Person", "@id": PERSON_ID, "name": "Muhammad Dian", "url": BASE + "/",
         "sameAs": ["https://github.com/yanstd888", "https://x.com/yanstd88"]},
    ]
    pairs = [(item["q_id"] if lg == "id" else item["q_en"], item["a_id"] if lg == "id" else item["a_en"]) for item in faq]
    if pairs:
        graph.append({"@type": "FAQPage", "@id": url + "#faq",
                      "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in pairs]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def article_page(lg, a):
    c = L[lg]
    al = ART_L[lg]
    url = article_url(lg, a)
    en_url = BASE + "/articles/" + a["slug"] + "/"
    id_url = BASE + "/id/articles/" + a["slug"] + "/"
    if lg == "en":
        ll_href, ll_code, ll_text = "/id/articles/" + a["slug"] + "/", "id", "Bahasa Indonesia"
    else:
        ll_href, ll_code, ll_text = "/articles/" + a["slug"] + "/", "en", "English"
    faq = article_faq(a)
    pairs = [(item["q_id"] if lg == "id" else item["q_en"], item["a_id"] if lg == "id" else item["a_en"]) for item in faq]
    faq_html = "\n".join(f"      <details>\n        <summary>{esc(q)}</summary>\n        <p>{esc(ans)}</p>\n      </details>" for q, ans in pairs)
    related = [x for x in ARTICLES if x["slug"] != a["slug"]]
    rel_html = "\n".join(
        f'          <li><a href="{article_url(lg, x)}"><span class="r-name">{esc(x["title"][lg])}</span>'
        f'<span class="r-note">{esc(article_date(lg, x["date"]))}</span></a></li>' for x in related)
    home = "/id/" if lg == "id" else "/"
    head = head_common(lg, a["title"][lg], a["desc"][lg], url, en_url, id_url,
                       a["title"][lg], "article", article_json_ld(lg, a, url, faq), ll_href, ll_code, ll_text)
    return head + f"""
<main id="top">
  <article class="article wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{home}">{al['breadcrumb_home']}</a> <span aria-hidden="true">/</span> <a href="{articles_index_url(lg)}">{al['breadcrumb_articles']}</a></nav>
    <h1>{esc(a['title'][lg])}</h1>
    <p class="meta">{al['published']} {article_date(lg, a['date'])} · <a href="{c['path']}">{al['author']}</a></p>
{article_body(a, lg)}
  </article>

  <section class="article-extra" id="faq">
    <div class="wrap">
      <h2 class="art-h2">{al['faq_h']}</h2>
      <div class="faq">
{faq_html}
      </div>
    </div>
  </section>

  <section class="article-extra" id="related">
    <div class="wrap">
      <h2 class="art-h2">{al['related_h']}</h2>
      <ul class="rows plain">
{rel_html}
      </ul>
    </div>
  </section>
</main>
""" + FOOTER_TMPL.format(footer_l=c["footer_l"], updated=c["updated"], source=c["source"])


def articles_index_json_ld(lg, url):
    graph = [
        {"@type": "CollectionPage", "@id": url + "#page", "url": url, "name": ART_L[lg]["index_title"],
         "description": ART_L[lg]["index_desc"], "inLanguage": lg, "isPartOf": {"@id": BASE + "/#website"}},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": ART_L[lg]["breadcrumb_home"], "item": BASE + ("/id/" if lg == "id" else "/")},
            {"@type": "ListItem", "position": 2, "name": ART_L[lg]["breadcrumb_articles"], "item": url},
        ]},
        {"@type": "ItemList", "@id": url + "#list", "itemListElement": [
            {"@type": "ListItem", "position": i, "url": article_url(lg, a), "name": a["title"][lg]}
            for i, a in enumerate(ARTICLES, 1)]},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def articles_index_page(lg):
    c = L[lg]
    al = ART_L[lg]
    url = articles_index_url(lg)
    en_url = BASE + "/articles/"
    id_url = BASE + "/id/articles/"
    if lg == "en":
        ll_href, ll_code, ll_text = "/id/articles/", "id", "Bahasa Indonesia"
    else:
        ll_href, ll_code, ll_text = "/articles/", "en", "English"
    cards = "\n".join(
        f"""      <article class="art-card">
        <h2><a href="{article_url(lg, a)}">{esc(a['title'][lg])}</a></h2>
        <p class="meta">{article_date(lg, a['date'])}</p>
        <p>{esc(a['desc'][lg])}</p>
      </article>""" for a in ARTICLES)
    head = head_common(lg, al["index_title"], al["index_desc"], url, en_url, id_url,
                       al["index_h"], "website", articles_index_json_ld(lg, url), ll_href, ll_code, ll_text)
    return head + f"""
<main id="top">
  <div class="article-head wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{c['path']}">{al['breadcrumb_home']}</a> <span aria-hidden="true">/</span> <span>{al['breadcrumb_articles']}</span></nav>
    <h1>{al['index_h']}</h1>
    <p class="sub">{al['index_sub']}</p>
  </div>
  <div class="wrap">
    <div class="art-list">
{cards}
    </div>
  </div>
</main>
""" + FOOTER_TMPL.format(footer_l=c["footer_l"], updated=c["updated"], source=c["source"])


def not_found():
    en, idn = L["en"], L["id"]
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{en['nf_title']}</title>
  <meta name="robots" content="noindex">
  <meta name="theme-color" content="#0a2230">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="stylesheet" href="/style.css">
</head>
<body>
<main id="top">
  <div class="hero">
    <div class="wrap">
      <h1><span class="wordmark">404</span> <span class="tagline">{en['nf_h']}</span></h1>
      <p class="lead">{en['nf_p']} <a href="/">{en['nf_a']}</a>.</p>
      <p class="lead" lang="id">{idn['nf_p']} <a href="/id/">{idn['nf_a']}</a>.</p>
    </div>
  </div>
</main>
</body>
</html>
"""


def sitemap():
    def entry(en_loc, id_loc, lastmod):
        block = """  <url>
    <loc>{loc}</loc>
    <lastmod>{lastmod}</lastmod>
    <xhtml:link rel="alternate" hreflang="en" href="{en_loc}"/>
    <xhtml:link rel="alternate" hreflang="id" href="{id_loc}"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{en_loc}"/>
  </url>
"""
        return block.format(loc=en_loc, lastmod=lastmod, en_loc=en_loc, id_loc=id_loc) + block.format(loc=id_loc, lastmod=lastmod, en_loc=en_loc, id_loc=id_loc)
    def plain(loc, lastmod):
        return f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{lastmod}</lastmod>\n  </url>\n"
    body = [entry(BASE + "/", BASE + "/id/", UPDATED),
            entry(BASE + "/articles/", BASE + "/id/articles/", ARTICLES[0]["date"] if ARTICLES else UPDATED)]
    for slug in ("superblood", "bloodwall", "awesome-blood-agents"):
        body.append(plain(f"{BASE}/{slug}/", UPDATED))
    for a in ARTICLES:
        body.append(entry(article_url("en", a), article_url("id", a), a["date"]))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "".join(body) + "</urlset>\n")


def main():
    (ROOT / "id").mkdir(exist_ok=True)
    (ROOT / "index.html").write_text(page("en"), encoding="utf-8")
    (ROOT / "id" / "index.html").write_text(page("id"), encoding="utf-8")
    for lg in ("en", "id"):
        base = (ROOT / "id" / "articles") if lg == "id" else (ROOT / "articles")
        base.mkdir(parents=True, exist_ok=True)
        (base / "index.html").write_text(articles_index_page(lg), encoding="utf-8")
        for a in ARTICLES:
            dest = base / a["slug"]
            dest.mkdir(exist_ok=True)
            (dest / "index.html").write_text(article_page(lg, a), encoding="utf-8")
    (ROOT / "404.html").write_text(not_found(), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    (ROOT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY + "\n", encoding="utf-8")
    print(f"built: index.html, id/index.html, {len(ARTICLES) * 2} article pages, 2 article indexes, 404.html, sitemap.xml, {INDEXNOW_KEY}.txt")


if __name__ == "__main__":
    main()
