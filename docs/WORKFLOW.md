# How we work on this site

The short version for anyone (or any assistant) picking this up: **edit, check in the browser, commit to main, deploy.** Say "follow docs/WORKFLOW.md" and the steps below are the default.

## Words we use

| You say | It means |
|---|---|
| **run it** / **dev server** | Start the watcher and live-reload server (below), open http://localhost:8771/ |
| **check it** | The browser check list below, on the sections that changed, English and Swahili |
| **commit** | `git pull --rebase origin main`, build, commit to `main`. Plain message, no AI attribution lines |
| **push** | `git push origin main` (eddiegulay). Does not deploy |
| **deploy** / **ship** | Commit if needed, then `tools/deploy.sh --check`: pushes origin and deploys to Vercel |
| **pull** | `git pull --rebase origin main`, rebuild, say what came in |

## 1. Dev server

Two background processes, from the repo root:

```bash
pnpm dlx chokidar-cli "src/gen.py" "shared/**/*" "build.py" --initial=false -c "python3 build.py"
pnpm dlx browser-sync start --server site --port 8771 --files "site/**/*" --no-open --no-notify --reload-debounce 500
```

Saving any source file rebuilds `site/` and reloads the browser. browser-sync answers range requests, so videos stream.

## 2. Where to edit

- **Words and markup:** `src/gen.py` only. English and Swahili live there; every copy change goes into both (`*_SW`, `prow_sw`, `sw_*`).
- **Style:** `shared/css/site.css`. **Behaviour:** `shared/js/site.js`.
- **Media:** `shared/media/`. The build copies only files the pages use.
- **Never edit** `site/`, `src/page.html`, `src/sw.html`, `src/root/`: they are generated. `site/` *is* committed (Vercel serves it), so always build before committing.

## 3. Design rules

- Calm motion: native scroll, one hero zoom through the O, reveals that play once. No pinning, scroll-jacking or scrubbed effects without asking. The hero headline fades in place; it never slides.
- Type: Figtree for text; Fraunces (soft, wonky) for the orange accent words in `<em>` and numbers.
- Colour: cream `#FBF8F2`, ink `#131915`, orange accent `#E0621A` / `#F47E28`, yellow buttons `#F6CE40`.
- Still paper grain on the page; moving film grain only on top of videos.
- Only pills, the source "i" and the testimonial cards are rounded or tilted. No shadows, no side bars on text.
- Sources: a fact gets a small "i" next to it (hover or tap shows the source). No visible "Source:" lines, no repeated labels like "Where Twiga helps".
- WhatsApp pill: shows from "What Twiga is" to the FAQ; hidden in the hero, the problem rows, the closing quote and footer, and wherever an inline Send Hi button is on screen.

## 4. Content rules

- Every number needs a real source we have read. If it can't be verified, leave it out.
- Testimonials are general: subject and form only, no names, no towns. Invented quotes stay flagged as placeholders in `gen.py` (`PLACEHOLDER_TEACHER_QUOTES`) until real ones arrive.
- Students' faces show in the classroom clips: use clips with consent, or where students are seen from behind.

## 5. Check it (browser)

On http://localhost:8771/ and http://localhost:8771/sw/:

1. Console has no errors; no broken images or videos.
2. Hero: headline fades in without sliding; the clip in the O fills the letter exactly and appears only after the headline settles; the zoom into the video is smooth.
3. Every changed section at desktop width and at phone width (about 390px). Text not clipped, nothing overlapping.
4. Hover states that changed: side rail popup, source "i", buttons.
5. WhatsApp pill appears and hides per the rule above.
6. Reduced motion (`prefers-reduced-motion`) still shows everything, without animation.

`tools/` has Playwright helpers for screenshots (`cap.py`, `fullpage.py`), QA (`qa.py`) and perf (`perf.py`); they read `TWIGA_URL`.

## 6. Media

Looping background video, no audio, starts fast:

```bash
ffmpeg -i in.mp4 -an -vf "scale=1280:-2:flags=lanczos,fps=24" -c:v libx264 -preset veryslow -tune film \
  -crf 30 -maxrate 850k -bufsize 1700k -profile:v high -pix_fmt yuv420p -g 48 -movflags +faststart out-1280.mp4
# phone version: scale=854, -crf 31 -maxrate 420k -bufsize 840k
```

Keep the new file only if it is smaller and a frame looks the same. Raw classroom clips are in `shared/media/videos/teaching/` (see its README).

## 7. Git and deploy

- Work on `main`. Pull with rebase before committing. No `Co-Authored-By` or other AI attribution in commits.
- `origin` is `eddiegulay/site-v2-story`. The live preview https://site-v2-story.vercel.app deploys from a copy, `groundhelio/site-v2-story` (remote `vercel`), because Vercel Hobby only builds commits authored by groundhelio.
- `tools/deploy.sh --check` does the whole thing: pull, build, refuse if anything is uncommitted, push origin, push an empty groundhelio-authored commit to `vercel` main, wait for the live site. Dashboard: https://vercel.com/groundhelios-projects/site-v2-story/deployments
