# Site hero: how the brand's frame, guiding line and signature move are applied on the website

The brand guide (`brand/index.html`) states the general rules: the frame and notch (Layout, Elements), the guiding line (Elements), sequence, leaving and the signature move (Motion). This file holds the website values. Code: the hero block in `shared/js/site.js`, `.hero*` rules in `shared/css/site.css`, `hero()` in `src/gen.py`.

## Structure
- One unit. The video is clipped by one outline (frame plus notch, all corners 10px). Nothing is painted over the video.
- One state object and one `render()`; two drivers write the state: the load timeline and the scroll position.

## Values
| Part | Value |
|---|---|
| Frame | 84px from the top (72px on phones), gutter `clamp(12px,1.9vw,28px)`, corners 10px |
| Headline | White, on the photo, top left: 4vw in from the frame, 10vh down. It stays on the photo (user, 2026-12-27), although the brand book puts words below it. Ink shade behind it: from the left on wide screens, from the top on phones |
| Notch | Bottom right; buttons align to the frame's right and bottom edges; 14px above and left of them |
| Buttons | Primary "Watch what Twiga is" with a 28px round white play mark, in ink; "Send Hi on WhatsApp" in gold. Phones: watch becomes a 48px round button, label kept for screen readers |
| Guiding line | 1.5px lake, 5px outside the buttons: down the watch button's left, along its bottom, up the gap, along WhatsApp's top, down its right. Stays once drawn |
| Video | 1280px file plus a 720px phone file, silent loop, starts 12% enlarged and settles as the frame opens |

## Load sequence (one move at a time)
Headline lines fade in (700ms, 80ms apart); frame corner squares (450ms); notch grows to the watch button (650ms); watch fades in (450ms); notch corners round (550ms, the pause); notch grows as WhatsApp pushes in (750ms, fading in from 350ms); guiding line draws (1.6s). About 7s.

## Scroll (drives the state both ways)
Over the first 30% of the hero's scroll the load plays in reverse: line retracts, WhatsApp pushes out, watch fades, notch closes keeping its round corners, frame corner rounds. The headline wipes out line by line, last line first, ending as the last button goes. Then the frame opens to full bleed, the video dims and the belief rises in. Scrolling before the load ends completes it first.

## Reduced motion and no JavaScript
The frame is static and the buttons sit in a white strip below it.
