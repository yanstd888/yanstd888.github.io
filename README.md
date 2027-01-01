# yanstd.dev

Source of [yanstd.dev](https://yanstd.dev/), the site of YANSTD (Muhammad Dian), independent builder of open-source AI tools. Hosted on GitHub Pages.

## Projects

- [9RouterX](https://github.com/yanstd888/9routerx): self-hosted AI router and LLM gateway.
- [awesome-free-ai](https://github.com/yanstd888/awesome-free-ai): catalog of free AI models, APIs and tools.
- [humanizer-lint](https://github.com/yanstd888/humanizer-lint): prose linter against robotic AI tone.
- [SUPERTOKEN](https://supertoken.id/): AI tokens and free models.

## Design

Harbour-blue ground, stencil lettering and one container colour per project, since the projects route requests the way a port routes cargo. Fonts are self-hosted (Big Shoulders Stencil for display, Instrument Sans for text). Motion is limited to the hero containers docking and the route line, and is switched off under `prefers-reduced-motion`. The only JavaScript is the mobile menu (`assets/main.js`); the site works without it.

To recolour a project, change its `color` in `scripts/build.py` (classes `c-*` in `style.css`).

## How the site is built

Plain static HTML, no framework. The two pages (`index.html` in English, `id/index.html` in Indonesian), `404.html` and `sitemap.xml` are **generated** from one data file:

```bash
python3 scripts/build.py
```

Edit content in `scripts/build.py`, run it, commit the generated files. Do not hand-edit the generated HTML.

`robots.txt`, `llms.txt`, `site.webmanifest`, `CNAME` and the assets are maintained by hand.

## Adding a project

1. Add an entry to `PROJECTS` in `scripts/build.py` (English and Indonesian text).
2. Set `site` to the project's own subdomain (for example `https://9routerx.yanstd.dev/`) once it is live.
3. Add it to `llms.txt`, bump `UPDATED`, run the build.

## DNS (Cloudflare, DNS only / grey cloud)

- `A` records for the apex `yanstd.dev` to the four GitHub Pages IPs listed in the GitHub docs.
- `CNAME` `www` and one CNAME per project subdomain to `yanstd888.github.io`.
- `TXT` `_github-pages-challenge-yanstd888` for domain verification. No wildcard records.
