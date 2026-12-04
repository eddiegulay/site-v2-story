# Twiga site

A one-story scrolling site for Twiga, a teaching companion on WhatsApp for Tanzania's secondary school teachers. The story runs: a hero that zooms through the O of "companion" into a classroom video, the gaps teachers face (with sources), the numbers, what Twiga is, teacher testimonials, the film, a teacher's voice, partners, questions teachers ask, a closing line and a dark footer. A Swahili page lives at `/sw/`.

**How we work (dev server, checks, commit, deploy): [`docs/WORKFLOW.md`](docs/WORKFLOW.md).** Live preview: https://site-v2-story.vercel.app, deployed with `tools/deploy.sh --check`.

## Layout

- `src/gen.py`: all page content and markup. Writes `src/page.html`, `src/sw.html` and `src/root/` (robots.txt, sitemap.xml, site.webmanifest). Edit this, never the generated files.
- `shared/`: CSS, JS, fonts, vendor (GSAP, ScrollTrigger, CustomEase), logos, media, and `seo/` (share image, logo, icons).
- `build.py`: runs `gen.py` and assembles `site/`, copying only the media and logos the pages use.
- `site/`: the built static site. Serve this folder.
- `src/make_media.py`: crops and grades photos into `shared/media/` (needs `TWIGA_DRIVE_MEDIA` and `TWIGA_V2_MEDIA`).
- `tools/make_seo.py`: renders the share image and icons into `shared/seo/` with headless Chrome.
- `tools/`: capture, QA, perf and recording helpers (Playwright). They read `TWIGA_URL` (default `http://localhost:8771/`) and write to `shots/`, `parts/` and `presentation/`, which git ignores.

```bash
python3 build.py
npx serve site -l 8771
```

Then open http://localhost:8771/ (or use the auto-reload setup in `docs/WORKFLOW.md`). Use a server that answers HTTP range requests (`serve` does; `python3 -m http.server` does not), or the videos will not stream or seek.

Add `?review=1` to show unfinished stat and claim placeholders. They stay hidden on the default page until real figures are supplied.

## Notes

- Native scroll with GSAP ScrollTrigger for the hero zoom and play-once reveals. With reduced motion, or if the scripts fail to load, the page falls back to a static layout.
- Fonts: Figtree (text), Fraunces (orange accent words and numbers).
- Design and content rules: `docs/WORKFLOW.md`.
- SEO steps outside this repo: `docs/seo-offpage.md`.
