# PWC Academia — Preventative Well Control Study App

An independent, self-contained bilingual (ES/EN) study app for the **Preventative Well Control (PWC)** course: 4 days of field-guide content, flashcards, interactive quizzes, and a 50-question Final Exam with automatic grading at an 85% pass threshold.

No audio or video — just well-organized information, summaries, and explanations, built for quick review and self-testing.

## Try it

Open `index.html` directly in any browser — it's a single, self-contained file with no server, no build step, and no external dependencies. You can:

- Download this repo and double-click `index.html`, or
- Open it via GitHub Pages (if enabled for this repo under Settings → Pages → deploy from `main` branch, root).

Your quiz scores and flashcard progress are saved locally in your browser (`localStorage`) and persist between visits on the same device/browser.

## Contents

- **Day 1** — Well Integrity, Barriers and the Macondo Case
- **Day 2** — WBEAC, Barriers by Operation, Responsibilities and the North Sea Case
- **Day 3** — Pressures, Kicks, Conventional Methods and Kick Tolerance
- **Day 4** — Equipment, Shut-in, Gas Migration and Unconventional Methods
- **Final Exam** — 50 combined questions across all 4 days, 85% to pass

Each day includes a full Field Guide (Guía de Campo), a flashcard deck, and an interactive quiz with per-question hints and explanations.

## Repository structure

```
index.html      # The built, self-contained app (open this file to study)
data.json       # Parsed course data (quizzes, flashcards, guide HTML) consumed by index.html
build.py        # Build script: parses src/*.md into data.json
src/            # Source content in Markdown, per day/content-type
  D{1..4}_guide_{es,en}.md    # Field Guide text
  D{1..4}_cards_{es,en}.md    # Flashcards (P:/R: or Q:/A: pairs)
  D{1..4}_quiz_{es,en}.md     # Daily quiz questions
  Exam_{es,en}.md             # Final Exam (50 questions)
```

## Rebuilding the app from source

If you edit any file under `src/`, regenerate `data.json` and reinject it into `index.html`:

```bash
python3 build.py          # regenerates data.json from src/*.md
```

Then re-embed the fresh `data.json` into the `<script id="data" type="application/json">` tag inside `index.html` (replacing its current contents) to produce an updated, fully standalone app file.

## Notes

- Quiz answer options are shuffled with a fixed seed at build time, so no question has a predictable always-same-letter answer pattern.
- Content is adapted from internal PWC training material for personal study purposes. This is an independent, unofficial project — not affiliated with or endorsed by SLB.
