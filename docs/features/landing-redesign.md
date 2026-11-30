# Landing page redesign: inspiration vibe

**Date:** 2026-12-01   **Repos:** site-v2-story   **ADR:** none   **Issue:** none
**Inspiration:** https://opportunity.waltonfamilyfoundation.org/opportunity-grows-when-people-can-shape-their-path

## Ask
> "this is the insporation. you will see that the images are not well, the motion is also not good. so iwould like you to check our inpiration site and identify how we are going to replicate its entire vibe to our site" (2026-12-01)
> "plan the entire update re updat the entire landing page" (2026-12-01)

## Current state
- The page is **generated**: `src/gen.py` (349 lines) writes `src/page.html`, then `build.py:3` runs it and copies `shared/` into `site/`. Edits go in `src/gen.py`, `shared/css/site.css` and `shared/js/site.js`, never in `page.html` or `site/` directly.
- **Images are small.** `src/make_media.py:8-22` crops tiles to 640–720px. The stat scenes are 1600×900 and the chapter photos 900×1125. On a retina screen, a tile shown 600px wide needs about 1,200px. Originals are read from `/workspace/twiga/drive-media/` (`src/make_media.py:3`), which is not on this machine.
- **Too many images and too much motion.** 28 `<img>` tags and 23 decorative colour squares (`chip`, `cchip`, `qchip`; e.g. `src/page.html:41,55,63,77,141,148`). There are 20+ scrubbed parallax effects at random speeds (`shared/js/site.js:73-77, 101-103, 141-143, 154-157, 165-166`), plus an orbit that pulls tiles in and flings them out (`site.js:80-97`). Page height is about 34,500px across 18 sections.
- **What we already have and can reuse:** Lenis + GSAP ScrollTrigger (`site.js:38-45`), the headline line-mask reveal (`site.js:52-58`), the pinned stat scenes with a clip wipe and slow zoom (`site.js:106-134`), the drawn SVG rings and dots (`.viz__*`), the dark tone flip (`site.js:181-183`), the progress rail, the WhatsApp pill and static grain (`site.css:33`).

## What the inspiration does (measured 2026-12-01)
- About 12 large photos on a 24,000px page, grid-anchored, one per idea. The hero is about 1,760px wide and the side photos 575–840px, all served at roughly 1.5–2× their displayed size.
- Five motions, repeated:
  - **M1** headline line-mask reveal on load.
  - **M2** hero frame widen: the frame scales horizontally 0.81→1 while the image inside counter-scales 1.25→1, over the first 750px of scroll.
  - **M3** pinned photo frame on a ~3.6-screen track: the next photo slides up inside an `overflow:hidden` frame, the current one zooms 1.20→1.27 and drifts slightly.
  - **M4** a thin white SVG ring, arc or box over the photo, with a yellow pill label, that draws and changes with each step.
  - **M5** dark split section: text on the left, pinned photo on the right.
- Everything else stays still: one centred text column with plenty of space. An animated noise canvas sits over the page at about 3% opacity (`mix-blend-mode: multiply`).

## Decisions
| # | Decision | Decided by | Date |
|---|---|---|---|
| D1 | You supply the full-resolution originals. They are re-exported at 2400px (full-bleed) and 1600px (framed) as AVIF + WebP + JPG with `srcset`. | User | 2026-12-01 |
| D2 | Keep all copy and all 8 chapters, but rebuild the layout. The collage and question sections become quiet text beats, "breather" is removed, "limits" and "practice" merge, and each before / during / after chapter plus its dark list becomes one pinned dark split. Target height: 22,000–26,000px. | User | 2026-12-01 |
| D3 | Photo annotations use **yellow** pill labels with short words ("Before class", "1 teacher", "Form 2 Civics"), not numbers. The orange accent stays for the WhatsApp buttons only. Yellow is `#E8E23A` (adjust once on screen if needed). | User | 2026-12-01 |
| D4 | Each phase is checked in Chrome: build, serve, scroll, screenshot the changed sections. | User | 2026-12-01 |

## Design
New section order (in `src/gen.py`). M1–M5 are the five motions described above.

| # | Section | Built from | Motion |
|---|---|---|---|
| 0 | Hero: headline, plus a wide classroom photo under it | `hero` + new `.hero__frame` | M1 + M2 |
| 1 | [01] Belief: centred text column, then one large photo with a ring | `belief` | fade-in, M4 |
| 2 | Beat: "Every classroom is different…" | `collage` (tiles and chips removed) | fade-in |
| 3 | [02] "What does a teacher *need* today?" plus the line about how we listened (opens the drawer) | `question` + `source` merged | fade-in |
| 4 | Pinned frame: 4 scenes, a portrait frame in the centre, text switching left and right | `scenes`, rebuilt | M3 + M4 |
| 5 | [03] Work: 2 rows, video and text, rings drawn | `work` (tape and parallax removed) | M4 |
| 6 | [04] What holds teachers back, plus the practice paragraph, with one large photo | `limits` + `practice` merged | fade-in |
| 7–9 | [05] [06] [07] dark split: header, body, list and button on the left; a pinned frame on the right that goes photo → chat screenshot, with a yellow label | `chap` + `dark`, merged per chapter | M5 + M3 + M4 |
| 10 | [08] Meeting: list plus chat with ring, then one large team photo | `meeting` (strip removed) | M4 |
| 11 | Quote: line-mask reveal only | `quote` (floating photos removed) | M1 |
| — | Footer, menu, rail, pill, drawer | unchanged | — |

- **JS:** delete the drift, orbit and chip effects. Rebuild the scenes around one reusable `frame(el, steps)` (M3+M4), used by section 4 and sections 7–9. Add `heroWiden()` (M2). Reveals use the existing `ScrollTrigger.batch` (`site.js:172`).
- **CSS:** remove the `.chip*`, `.ctile`, `.qtile`, `.tape` and scattered-position rules. Add `.frame`, `.frame__slide`, `.tag--yellow` and `.split`. Switch the grain to a fixed `<canvas>` animated at about 12fps, at opacity .03 with multiply blending.
- **Images:** one `pic()` helper (`gen.py:9`) gains `srcset`/`sizes` with 1× and 2× widths. `make_media.py` gains an `ORIG` path argument and outputs `<name>-1600` / `<name>-2400` files.

## Must not change
- WhatsApp number and links, GitHub and site links: `grep -c 255743464912 site/index.html` returns the same count as before.
- Chapter anchors `#ch01`–`#ch08`, the menu, the rail and the pill counter "0X / 08": clicking each menu item lands on its chapter.
- `?review=1` still shows the STAT, QUOTE, SOURCE and CONFIRM placeholders, and the default page still hides them.
- Reduced motion (`site.js:62`, `reducedMotion()`): no scrubbed motion, everything visible.
- Mobile at 390px wide: no horizontal scroll, and frames stack above the text.

## Phases and to-do

Estimate: ~14h of work, plus waiting for the originals. Verification: in the browser per phase (D4).

| Phase | Delivers (observable) | Traces to | Pass when | Estimate | Status |
|---|---|---|---|---|---|
| 1 | Calm page: new section order, no chips or drift, ~24k px | Ask: "the motion is also not good" + D2 | `scrollHeight` is 22,000–26,000 at a 953px viewport; `document.querySelectorAll('.chip').length === 0`; all 8 menu anchors land | 4h | verified |
| 2 | The five inspiration motions, plus yellow labels and canvas grain | Ask: "replicate its entire vibe" | Hero frame width ratio ≈0.81 at scroll 0 and 1.0 at 750px; in section 4 the frame shows a different photo at 25%, 50% and 75% of its track; yellow labels are visible in sections 4 and 7–9; no console errors | 6h | verified |
| 3 | Sharp images from the originals | Ask: "the images are not well" + D1 | For every visible `<img>` at DPR 2, `naturalWidth ≥ 1.5 × displayed width`; total `site/` size ≤ 12MB | 3h | partial |

### Phase 1: Structure and calm
- [ ] T1.1 `src/gen.py`: rewrite the section emitters to the 12-row order in Design; delete the chip emitters and the collage, question, source, practice and quote photo fields. Traces: D2
- [ ] T1.2 `shared/js/site.js`: delete collage drift (73-77), the orbit (80-97), source parallax (100-103), limits/practice/dark/quote drift (141-143, 154-157, 165-166) and the hero chip parallax (66). Traces: Ask "motion is also not good"
- [ ] T1.3 `shared/css/site.css`: remove the chip, tile, tape and scattered-image rules; add a centred text-beat layout (max ~34ch, about 30vh of padding above and below). Traces: Required by T1.1
- [ ] T1.4 Run `python3 build.py`, serve, and run the Phase 1 check plus the Must-not-change checks.

Check: at http://localhost:8771/, run the JS check in Chrome and screenshot sections 0–3 and 10–11.

### Phase 2: Inspiration motion system
- [ ] T2.1 Hero `.hero__frame` with `heroWiden()`: the frame scales horizontally 0.81→1 while the image inside counter-scales 1.25→1, scrubbed from 0 to 750px. Traces: M2
- [ ] T2.2 `frame(el, steps)`: pins the frame and steps through photos, each new one sliding up from 100% to 0% inside it, while the current photo zooms 1.20→1.27. On each step the SVG annotation redraws and the side text cross-fades. Traces: M3, M4
- [ ] T2.3 Section 4 rebuilt with `frame()` (4 steps, track of about 3.6 screens). Traces: Required by T2.2
- [ ] T2.4 Sections 7–9: the `.split` dark layout using `frame()` with 2 steps (photo → chat screenshot). Merge each `dark` list into its `chap`. Traces: M5, D2
- [ ] T2.5 `.tag--yellow` labels on every annotation (D3). Rings are white, 1.5px. Traces: D3
- [ ] T2.6 Grain canvas replaces `.grain` (`site.css:33`), and is removed under reduced motion. Traces: Ask "entire vibe"
- [ ] T2.7 Reduced-motion and 390px mobile pass on the new frames (stack, no pin). Traces: Must not change

Check: screenshots at hero scroll 0 / 375 / 750, at section 4 progress 25 / 50 / 75%, and one per chapter split; the console has no errors.

### Phase 3: Sharp images
- [ ] T3.1 `src/make_media.py`: take an `ORIG` folder argument and export `-1600` and `-2400` versions (AVIF, WebP, JPG) with the existing grade `G` (`make_media.py:5`). Traces: D1
- [ ] T3.2 Pick about 12–15 photos with faces and hands at work. Drop the video-frame stills (`t-phonehands`, `t-teacherlab`, which were cut from `-frame-` files). Traces: Ask "images are not well"
- [ ] T3.3 `pic()` / `scene_pic()` in `gen.py:9-17` gain `srcset` and `sizes`; update `src/sizes.json`. Traces: Required by T3.1
- [ ] T3.4 Build and run the Phase 3 check.

Check: the JS sharpness check returns zero failing images; screenshot the hero and section 4 at 100% zoom.

## Result (2026-12-01)
- Phase 1: page height 24,061px at a 953px viewport, 0 `.chip`, all 8 chapter anchors present, 6 WhatsApp links (same as before), 16 `?review=1` placeholders visible, mobile 390px has no horizontal scroll.
- Phase 2: hero width ratio 0.810 / 0.903 / 0.997 at scroll 0 / 375 / 750. Scenes frame shows slides 1, 2, 3, 4 with their own tag at 12 / 30 / 62 / 95% of the track. Chapters swap photo to chat. No console errors.
- Phase 3, partial: originals were found in `~/Downloads` for 4 photos only (hero, lab, chat close-up, team), exported at 1000 to 2400px as WebP + JPG (no AVIF). The `st-*`, `pn-*`, chat screenshots and the `c-*` videos still use the existing files. Story zoom was reduced to 1.06 to 1.12 so they stay at or above about 1.5x.
- Not verified: reduced motion in a real `prefers-reduced-motion` browser (it uses the same static CSS that the phone chapters use, which was checked).

## Open questions
| # | Question | Owner | Blocks phase |
|---|---|---|---|
| Q1 | Originals for the scene photos (`st-*`), chapter photos (`pn-*`) and the two `c-*` clips (480px) | User | 3 (rest) |
| Q2 | Which photo leads the hero (a wide classroom shot)? Until the originals arrive, Phase 2 uses `st-room` (1600px). | User | none (3 swaps it) |

## Noticed, not planned
- `src/make_media.py:3` hard-codes `/workspace/twiga/...` paths that don't exist on this machine.
- The STAT, QUOTE, SOURCE and CONFIRM placeholders are still empty (`src/page.html:113,130,246,269,284`).
- `site/` is committed build output. A rebuild changes it in the same commit.

## Addendum: ideas from farmafrica.org (2026-12-01)
Ask: "build all five, placeholders for now".
1. Hero zooms through the O of "companion" into a full-screen classroom video (`hero-1920/1080.mp4` from `PXL_20260522_084407468.mp4`, `make_media.py hero ~/Downloads`), then the [01] belief lands over it. Replaces the old hero frame and `.belief` section. Verified: video shows in the O at load, fills the screen at about 1.25 screens of scroll, belief visible after; menu [01] lands on it; works at 390px.
2. "Did you know?" row after the scenes story, three numbers. Placeholder `00` plus `STAT` notes (visible with `?review=1`). The four hidden STAT notes in the story steps moved here.
3. Evidence sentence in a dark panel over the full-bleed `h-classroom` photo in [04], key phrase in yellow, plus an `EVIDENCE` placeholder.
4. A teacher's voice section before the closing quote: empty photo frame and placeholder quote, name and school. The old `QUOTE` note on the closing quote was removed.
5. Section tones: sand for facts and voice, dark for [03] work and the evidence photo, on top of the existing dark chapters. `data-tone` now supports `dark` and `sand`.
Page is now about 30,000px (hero pin is 340vh). Site 8.4 MB.
Not verified: reduced motion and no-JS static hero in a real browser.
