# SEO: steps outside this repo

The page itself is ready (title, description, link previews, icons, structured data, sitemap, Swahili page). Ranking now depends on these steps, which need team accounts. Do them once the page is live at https://twiga.ai.or.tz/.

## 1. Before going live

- [ ] Change `SITE` in `src/gen.py` if the address is not `https://twiga.ai.or.tz`, then run `python3 build.py`.
- [ ] Keep `/guide/teachers` and `/guide/developers` live (they are listed in `sitemap.xml`), or remove them from `src/gen.py` (`root['sitemap.xml']`).
- [ ] Serve `site/` with long cache headers for `/assets/` (for example `Cache-Control: public, max-age=31536000, immutable`) and HTTP range requests on `.mp4` (most hosts do this already).
- [ ] Replace the `[SCOPE]` placeholder in the "Questions teachers ask" section with the forms and subjects Twiga covers. Check with `?review=1`.

## 2. Search engines (week 1)

- [ ] Google Search Console: add the domain `twiga.ai.or.tz` (DNS verification), submit `https://twiga.ai.or.tz/sitemap.xml`, then use URL Inspection on `/` and `/sw/` and press "Request indexing".
- [ ] Bing Webmaster Tools: import from Search Console. Bing also feeds ChatGPT search and Copilot.
- [ ] Check the Organization and logo with https://search.google.com/test/rich-results and the link preview with https://www.opengraph.xyz/. Send the link to yourself on WhatsApp to see the card.

## 3. Links that point to the site (weeks 1 to 4)

Use the same name and words everywhere: "Twiga, a free AI teaching assistant for Tanzanian teachers on WhatsApp".

- [ ] GitHub `Tanzania-AI-Community/twiga`: set the repo "Website" field to `https://twiga.ai.or.tz`, put the link at the top of the README, add topics `ai`, `education`, `teachers`, `tanzania`, `whatsapp`, `swahili`.
- [ ] MIT Solve entry (https://solve.mit.edu/solutions/95463): add the website link.
- [ ] Partner and supporter sites: ask Tanzania AI Community (ai.or.tz), KTH AI Society, Aalto AI Society and TIB to link to the site from their project pages.
- [ ] Meta Llama Impact Grant: ask for the website to be linked on any page that names Twiga.
- [ ] LinkedIn, X and Discord profiles: website field set to the site.
- [ ] Tanzanian press (The Citizen, Daily News, Mwananchi) and education blogs: a short story about teachers using Twiga, with the link.

## 4. Knowledge bases

- [ ] Create a Wikidata item for Twiga (instance of: software / chatbot; country: Tanzania; developer: Tanzania AI Community; official website; GitHub repo). AI assistants lean on Wikidata to identify projects.

## 5. Keep it fresh

- [ ] When numbers are confirmed (teachers onboard, subjects), add them to the page; real figures are what news sites and AI answers quote.
- [ ] Have a native Swahili speaker review `/sw/` (text lives in `FAQ_SW` and the `sw_page` block in `src/gen.py`).
