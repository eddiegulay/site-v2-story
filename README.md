# Twiga site

A one-story scrolling site for Twiga, a teaching companion on WhatsApp for Tanzania's secondary school teachers. The story runs: a hero that zooms through the O of "companion", the belief, a teacher's day, the numbers, what Twiga is, before, during and after class, meeting the moment, the film, a teacher's voice, questions teachers ask, a closing line, credits and a dark footer. A Swahili page lives at `/sw/`.

A "Send Hi on WhatsApp" pill stays at the bottom and opens `https://wa.me/255743464912`.

## Layout

- `src/gen.py`: all page content and markup. Writes `src/page.html`, `src/sw.html`, `src/facts.html` and `src/root/` (robots.txt, sitemap.xml, site.webmanifest). Edit this, never the generated files.
- `shared/`: CSS, JS, fonts, vendor (GSAP, ScrollTrigger, CustomEase, Lenis), logos, media, and `seo/` (share image, logo, icons).
- `build.py`: runs `gen.py` and assembles `site/`, copying only the media and logos the pages use.
- `site/`: the built static site. Serve this folder.
- `src/make_media.py`: crops and grades photos into `shared/media/` (needs `TWIGA_DRIVE_MEDIA` and `TWIGA_V2_MEDIA`).
- `tools/make_seo.py`: renders the share image and icons into `shared/seo/` with headless Chrome.
- `tools/`: capture, QA, perf and recording helpers (Playwright). They read `TWIGA_URL` (default `http://localhost:8771/`) and write to `shots/`, `parts/` and `presentation/`, which git ignores.

```bash
python3 build.py
npx serve site -l 8771
```

Then open http://localhost:8771/. Use a server that answers HTTP range requests (`serve` does; `python3 -m http.server` does not), or the videos will not stream or seek.

Add `?review=1` to show unfinished stat and claim placeholders. They stay hidden on the default page until real figures are supplied.

## Notes

- Smooth scroll uses Lenis and GSAP ScrollTrigger. With reduced motion, or if the scripts fail to load, the page falls back to a static layout.
- Only pills are rounded. No cards or shadows.
- Fonts: Libre Caslon Condensed (headings), Newsreader (text), Plus Jakarta Sans (labels and small text).
- SEO steps outside this repo: `docs/seo-offpage.md`.

- Teacher quotes: the Teacher voices section is built but off. Fill `TEACHER_QUOTES` in `src/gen.py` with two real quotes (quote, name, role, place, optional photo) and set `SHOW_TEACHER_VOICES=True`. It refuses to build with empty slots.
