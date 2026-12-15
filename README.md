# Fintech for PMs

A 12-week fintech course for product managers: one lesson a day, with questions, flashcards and interview practice.

## Update and publish

1. Lessons are read from the file set in `build.py` (override with `LESSONS_FILE=/path/to/fintech-lessons.md`).
2. `python3 build.py --serve` builds `site/` and previews it at http://localhost:8000.
3. `./publish.sh` builds, checks nothing private slipped in, commits and pushes. GitHub Pages deploys `site/`.

Each day can carry its own `### Glossary` and `### Key points` sections. Days that do not have them can be given them in `extras.md`.

## Credits

Fonts: Bricolage Grotesque and Instrument Sans, both licensed under the SIL Open Font License 1.1.
