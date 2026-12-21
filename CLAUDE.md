# Fintech for PMs

- The lessons source is `~/OpenBot/Agents/agent-6f36eafe-7e4c-4766-a6db-b77c0a026ee4/fintech-lessons.md`, written by another agent. Read it, never edit it.
- `prepared.md` holds lessons published ahead of the daily file (converted from the agent's `fintech-prepared-days-*.md` drafts). A day in the main lessons file replaces the copy there; if its questions changed, update that day's key points.
- `extras.md` holds each day's `### Glossary` (`- **Term:** definition`) and `### Key points` (one numbered line per question, points separated by `|`) under `## Day N`. `roadmap.md` holds the 12-week plan.
- To update the site: add any missing days to `extras.md`, then run `python3 build.py`. Everything in `site/` is generated and wiped on each build: never edit it by hand. Edit `src/` (`page.html`, `style.css`, `app.js`, `fonts.css`) instead.
- Every lesson gets its own page at `site/lessons/day-N-title/`, plus `site/glossary/`, `site/flashcards/`, `site/about/`, `sitemap.xml` and `robots.txt`. Each page carries its own title, description, canonical link, social card and JSON-LD.
- The public address lives in `site.json` (`url`). Until it is set there are no canonical links, social images or sitemap. `author` is optional and empty on purpose.
- Lesson URLs are folders, so preview with `python3 build.py --serve` (http://localhost:8000), not by opening files.
- Publish with `./publish.sh`: it builds, refuses to continue if `url` is unset or private-looking text is in `site/`, then commits and pushes only when something changed. GitHub Pages deploys `site/` through `.github/workflows/pages.yml` (Settings > Pages > Source: GitHub Actions). Safe to run daily.
- The page is English only.
- The site is public. The only personal details meant to be published are the author name and LinkedIn link (`site.json`) and the text in `about.md`, all chosen by the author. Keep everything else about the learner (profile, scores, answers, feedback) out of the lessons and `extras.md`.
