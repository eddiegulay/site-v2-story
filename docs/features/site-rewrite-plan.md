# Site rewrite to brand guide v1: plan

**Ask (2026-12-11):** "merge brandguide to develop. then update the site. you will have to study the entire site and apply these updates. this is a re-write and not a on top of update. so assess then plan the update"

**Branch:** `feature/site-rewrite` from `develop` (which now has the hero and the brand guide). Leaves are commits on it, in order; merge into `develop` when the user says so.

## Outcome
The English and Swahili pages are rebuilt from scratch on the brand guide at `brand/index.html`: four colours, Lexend only, guide type scale, 6px controls and 10px cards, calm motion. Both languages come from the same section functions, so they share layout, order and behaviour. The words stay as they are today.

## Acceptance criteria (whole epic)
1. On http://localhost:8771/ and /sw/, every computed text, background and border colour is one of the four brand colours or a guide strength (pencil 85, sky 85, evergreen 4 to 10, lake 12, pencil 14 and 55). A script in the browser lists zero others (photos and video excluded).
2. Every element computes to the Lexend family; Figtree and Fraunces files are gone from `shared/fonts` and `site/`.
3. No pill, yellow tag, ring, box annotation, grain, loading intro or floating WhatsApp button exists in either page's DOM.
4. /sw/ has the same section ids in the same order as /, with the same motion.
5. Every English word and every Swahili word on today's pages is still present (diff of visible text before and after shows only intended label changes).
6. Body text contrast meets the guide's table; Lighthouse accessibility 95 or more on both pages.

## Decisions
| Decision | Choice |
|---|---|
| Scope of rewrite | Full rewrite: new `site.css` and `site.js` written from empty, `gen.py` restructured into one function per section taking `lang`. |
| Copy | Kept word for word, both languages. Testimonials stay flagged as placeholders. |
| Swahili | Same structure, order, header, footer and motion as English (gains the closing quote and the hero belief block, using existing SW copy where it exists; where no SW copy exists, say so before inventing any). |
| Hero | Keep the scroll effect (frame opens, cutout closes, letter-by-letter wipe), restyled. The guide's motion page names it as the one scrubbed exception. |
| Kept extra | Tilted testimonial cards, without the yellow tape. |
| Removed | Opening logo intro, floating WhatsApp pill, paper and film grain, all pills, tags, rings and boxes on photos, Fraunces accents on `<em>` (emphasis becomes SemiBold or the lake 12% highlight, one per heading). |
| Primary call to action | Evergreen 6px button "Send Hi on WhatsApp"; secondary is the lake outline button. |
| Brand files | Regenerate og.jpg, favicon (svg, ico), apple-touch-icon, icon-192/512, logo.png, QR code, theme-color and manifest colours. |
| Out of scope | The deck (`deck/`, untracked, not ours), social media, new copy, new sections, deploy. |

## Survey (facts, file:line on develop at 49d78d0)
- Sources: `src/gen.py` 487 lines, `shared/css/site.css` 570, `shared/js/site.js` 361, `build.py` 38.
- English sections in order: hero (gen.py:43), gaps (103), facts (110), rows x5 (76, 90), proof (123), pair (130), teacher voices (200), film (139), voice (154), credits (256), faq (222), quote (243), footer (268). Chrome: sprite, grain, loader, header `.top`, chapter rail `nav.rail`, `.wapill` (287 to 299).
- Swahili `sw_page` (gen.py:443 to 474) is hand-written: no scripts, own header and hero, different order, no closing quote, footer twice.
- Old system: 15 tokens incl. cream, orange, yellow (css:6 to 16); about 40 hardcoded colours outside `:root`; 37 distinct font sizes against the guide's 9; Fraunces used in `em` and six other rules; radii 999px on 8 rules.
- Removed elements: `wa_pill` 3 calls, `tag` 3 calls (10 renders), ring and box annotations 16 calls, `.viz` drawing in js:317 to 332, grain js:182 to 198.
- Motion that stays: hero scrub (js:259 to 315), header capsule and travelling line (js:23 to 61), chapter rail (js:209 to 216), reveals once (js:340), lazy video (js:85 to 113), film player (js:140 to 180), tone blending (js:344).
- `build.py:28` copies every font file, so deleting old fonts from `shared/fonts` removes them from `site/`.
- Brand files to redraw: `shared/seo/og.jpg`, `shared/seo/favicon.svg`, `favicon.ico`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `logo.png`, `shared/logos/qr-whatsapp.svg`; colours also at gen.py:332 (theme-color) and gen.py:480 (manifest).

## How to run and check
- Dev server and watcher already run: http://localhost:8771/ and /sw/ rebuild on save (`python3 build.py`).
- Brand guide for reference: `brand/index.html` (serve the repo root, e.g. port 8772).
- Checks are in the browser via a console script (colours, fonts, DOM), plus screenshots at 1440 and 390 wide.

## Leaves (in order on one branch; each touches gen.py or site.css, so none run in parallel)
| Id | Deliverable | Size | Depends on | Pass when |
|---|---|---|---|---|
| 1.1 | Page shell on the new system: tokens, Lexend, type scale, buttons, header with capsule and links, chapter rail, footer, both languages from one generator; old fonts, grain, intro and floating pill removed | M | none | / and /sw/ show the new header and footer in Lexend; console finds no Figtree, Fraunces, `.grain`, `.loader`, `.wapill` |
| 1.2 | Hero restyled: frame, cutout and letter wipe in sky and evergreen, belief block, both languages | M | 1.1 | Scrolling the hero on / and /sw/ opens the frame and wipes the words both ways with no letter cut; colour script clean on the hero |
| 1.3 | Problem story: gaps, facts, five rows with photo captions instead of tags and rings, source "i" | M | 1.1 | Rows render on both pages with zero `.tag` and `svg.ann`; every fact keeps its source |
| 1.4 | What Twiga is: proof, chat pair, tilted teacher cards without tape, film player, voice | M | 1.1 | Film plays with custom controls on both pages; cards tilted, no tape; colour script clean |
| 1.5 | Trust and close: partners, FAQ, closing quote, join footer, both languages | M | 1.1 | Whole-page check: acceptance criteria 1 to 5 pass on / and /sw/ (this leaf proves the epic) |
| 1.6 | Brand files in the new look: share image, icons, logo PNG, QR, theme and manifest colours | S | 1.1 | Opening each file shows evergreen and sky, Lexend on og.jpg; `<meta name="theme-color">` is #F4F8FB |
| 1.7 | Docs on the new system: WORKFLOW.md section 3 points to the guide, guide motion page names the hero exception, brand-guide.md status | S | 1.5 | WORKFLOW.md has no mention of cream, Fraunces, pills or the O zoom |

## Noticed, not planned
- Brand guide has one stray colour `rgba(92,96,100,.6)` at brand/index.html:41.
- `c-board` image path in the Swahili rows misses `../` (gen.py:388); fixed for free by the shared generator in 1.3.
- About 15 dead CSS blocks (`.question`, `.drawer`, `.days`, `.chap`, `.meeting`, `.limits`) disappear with the new stylesheet.
- `deck/index.html` still uses the old tokens and fonts.
- `site/assets/fonts/lexend.woff2` is untracked on develop until the next build commit.
