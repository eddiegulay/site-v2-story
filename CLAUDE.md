# Twiga site

Read `docs/WORKFLOW.md` before changing anything. It defines what "run it", "check it", "commit", "push", "pull" and "deploy" mean here, the design and content rules, and the deploy path (`tools/deploy.sh --check`).

- Edit `src/gen.py`, `shared/css/site.css`, `shared/js/site.js`; never the generated `site/` or `src/*.html`. Change English and Swahili together.
- Check changes in the browser at http://localhost:8771/ (and `/sw/`) before saying they work.
- Commits: plain messages, no AI attribution lines.
