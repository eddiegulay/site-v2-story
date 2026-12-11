# Twiga brand guide, version 1

**Started:** 2026-12-11. **Branch:** `feature/brand-guide` (worktree `../site-v2-story-brand`). **Page:** `brand/index.html`.

## Why
The site was designed by feel. We studied the F1 brand guidelines (PDF in Downloads, 205 pages) for structure only: every rule has a value, a use and a reason. We did not copy its personality (extreme, tight) or any content.

## How to view
From the repo root: `python3 -m http.server 8772 --bind 127.0.0.1`, then open http://127.0.0.1:8772/brand/. It is standalone (its own CSS) and is not part of the generated site. Lexend is self-hosted at `shared/fonts/lexend.woff2` (variable, OFL), so it works offline.

## Decisions (user, 2026-12-11)
| Topic | Decision |
|---|---|
| Scope | Website, partner deck, documents. Out: social media, partner lock-ups, print. |
| Framing | First version. No "retired" or "what changed" content. |
| Colour | Four colours only: Evergreen `#0A261C` (primary), Pencil black `#2B2D2F` (text), Sky white `#F4F8FB` (ground), Lake blue `#24527A` (secondary: links, info, data). |
| Extra tones | None. Quieter needs use one of the four at a set strength: pencil 85% (secondary text), sky 85% on evergreen, evergreen 4 to 10% (panels), lake 12% (info), pencil 14% (decorative lines), pencil 55% (borders that matter). No pure white, no error red. |
| Proportion | Sky about 65%, evergreen about 25%, lake 5 to 10%, pencil is the text. |
| Rejected | Cream + clay orange + yellow (too close to Claude/Anthropic: `#FAF9F5`, `#D97757`, `#141413`). Sunset orange accent. Forest/sunset/cloud. |
| Type | One family: Lexend, weights 400, 500, 600. Nine-step scale (Display to Label). |
| Elements | No pill buttons, no yellow tags or drawn rings on photos, no shadows. Buttons 6px radius, cards and images 10px. Primary button evergreen; secondary lake outline. |
| Logo | Giraffe mark in one colour: evergreen on sky, sky on evergreen, or pencil. Clear space half the mark width, minimum 24px. No misuse page. |
| Colour page layout | Split statement opener ("Rooted like the forest" / "Open like the sky"), then square tiles with the name set large: Evergreen, Lake / Sky, Pencil. Evergreen and pencil never adjacent (1.1:1). |

## Research behind the colours
- Valdez and Mehrabian (1994): brightness raises pleasure and lowers arousal; saturation raises arousal; blue, blue-green and green most pleasant, yellow least.
- Wilms and Oberfeld (2018): arousal rises from blue and green to red, and with saturation.
- Blue is unaffected by red-green colour blindness, so evergreen and lake stay distinct.
- Tanzania flag: green for the land, blue for lakes and ocean.
- All text pairings 5.4:1 or higher (most above 11:1).

## Not done yet
- Apply the system to the site (`shared/css/site.css`, `src/gen.py`) and the deck. The site still uses the old palette, Figtree/Fraunces and yellow pills.
- Point `docs/WORKFLOW.md` section 3 at the guide.
- `feature/hero-window` (hero frame, cutout, typewriter) is still unmerged and separate from this branch.

## Accessibility pass (2026-12-11)
The first contrast table passed WCAG AA but was weak in practice: secondary text at 5.9:1, lake at 6.3:1, lake on its tint at APCA Lc 67, panels and swatches nearly invisible (1.2:1), and pass/fail shown by colour and strikethrough. Fixes:
- Lake deepened from `#2C5F8A` to `#24527A`: 7.7:1 on sky (AAA), still distinct from evergreen under deuteranopia.
- Secondary text strengths raised from 75% to 85%: pencil 8.2:1, sky on evergreen 8.9:1 (both AAA).
- Text on any tinted panel is full-strength pencil (10.7:1 or more). Lake on lake 12% is AA only, so bold or 18px+ only.
- Borders that mark a control or a meaningful edge use pencil 55% (3.3:1, WCAG 1.4.11). The 14% line is decorative only.
- The contrast table shows WCAG ratio, level and APCA Lc; pass/fail and do/don't use a check or cross icon plus words, not colour.

## Accent colour (2026-12-12)
Shoot lime `#C6F26E` added as the one accent, in the guide only (site not yet). Chosen for pop through lightness, not saturation: 12.5:1 with evergreen either way, calm green-yellow hue, reads as pale yellow under deuteranopia. Rules: fill with evergreen text, or text and marks on evergreen; never text, lines or icons on sky (1.2:1); at most one per screen; no strengths. Alternatives considered: acacia gold `#F2B33D` (too close to the removed yellow), hibiscus coral `#F27A6B` (too close to Claude orange), jacaranda `#9B8CF2` (weak pop).

**Replaced the same day:** the user rejected shoot lime. The accent is now jacaranda violet `#A493F5` (Tanzania's jacaranda trees): 6.2:1 with evergreen (APCA Lc 50, so text on it bold 16px+), 2.4:1 on sky (never text there), shifts toward blue under deuteranopia so never beside lake blue as a second meaning.

**Replaced again:** jacaranda was rejected as too unusual. The accent is now acacia gold `#F2B33D` (acacia flowers, the gold of the flag): 8.6:1 with evergreen (AAA, APCA Lc 66), 1.7:1 on sky (never text there), stays warm yellow under deuteranopia (9.3:1 from evergreen). Never as pills, tags or warnings, so it does not bring back the old yellow pill.

## Guide covers all of Twiga (user, 2026-12-12)
Website-only rules were generalised; website values live in `docs/features/site-hero.md`. Approved: slide and page margins about 5% of the width; the frame and notch are for openings (site first view, deck cover, report cover); the guiding line and the signature move (frame opening) appear once per piece.
