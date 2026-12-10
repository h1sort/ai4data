# Sesión 04 · deck y labs

Read `PLAN.md` first: run of show, timing, the one numbers table, and sources. The deck engine (`deck/engine.js`, `particles.js`, `styles.css`, `timer.js`, `tools/`) is copied from session 03; `fields.js` adds the session 04 backgrounds (`catalog`, `beam`, `orbit`).

## Working rules
- Slide text in Spanish with correct accents; code, file names and commit messages in English.
- Every number on a slide comes from the numbers table in `PLAN.md`. If you re-run a lab and a number changes, update the table, the slide and the notes together.
- `PREDICCIONES.md` was written before any run. Never edit past predictions; add rows.
- The question sets (`caso/metrics/questions_04.jsonl`, `hidden_04.jsonl`) and the catalog are fixed: changing them after seeing results is tuning to the test.
- Speaker notes: Spanish, first person, Carlos's spoken voice, end with the bridge to the next slide, stage directions in `<p class="dir">[…]</p>`, comprehension checks marked `¿?`.
- Students run everything with `uv run` from the repo root, one line per command. Python via uv.
- No network at runtime in the deck. Projector rules: text ≥ 28px on the 1920×1080 stage, labels ≥ 20px, keep the bottom 140px free.
- Never cut `ocultas`, `tu-buscador`, `agente-resultado` or `quien-fallo`.

## Publishing
Same as session 03: `uv run herramientas/publicar.py <path to h1sort-website>` from the repo root, then build, PR and merge in h1sort-website (`public/ai4data/04/`).
