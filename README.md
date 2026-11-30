# Twiga site

A one-story scrolling site for Twiga, a teaching companion for Tanzanian teachers, before, during and after class. Structure is modelled on a continuous editorial story: serif hero, belief, collage, question, listening, stat scenes, skilled work, limits, practice, before / during / after chapters, closing line, and a black footer. Tanzania AI Community and KTH AI Society are credited throughout.

A "0X / 08 · Send Hi on WhatsApp" pill stays at the bottom and opens `https://wa.me/255743464912`.

## Layout

- `site/` — the built static site. Open `site/index.html`, or serve that folder.
- `src/` — page HTML (`page.html`) and `gen.py` / `make_media.py`.
- `shared/` — CSS, JS, fonts, vendor (GSAP, Lenis), logos, media.
- `tools/` — capture, QA, perf and recording helpers used while building.
- `build.py` — regenerates `site/` from `src/` and `shared/`.

```bash
python3 build.py
python3 -m http.server 8771 --directory site
```

Then open http://localhost:8771/

Add `?review=1` to show unfinished stat and claim placeholders. They stay hidden on the default page until real figures are supplied.

## Notes

- Smooth scroll uses Lenis and GSAP ScrollTrigger. Respects reduced motion.
- Only pills are rounded. No cards or shadows.
- Fonts: Libre Caslon Condensed, Newsreader, Hanken Grotesk.
