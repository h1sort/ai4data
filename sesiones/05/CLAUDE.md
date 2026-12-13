# Sesión 05 · deck y labs

Read `PLAN.md` first: run of show, timing, the numbers tables and sources. The deck is not built yet; when it is, copy the engine from session 04 (`deck/engine.js`, `particles.js`, `styles.css`, `timer.js`, `tools/`). The slide outline is in `PLAN.md`.

## Working rules
- Slide text in Spanish with correct accents; code, file names and commit messages in English.
- Every number on a slide comes from the numbers tables in `PLAN.md`. Copilot behaviour is "por medir" until the rehearsal; never put a guessed copilot result on a slide.
- `PREDICCIONES.md` is written before any copilot run. Never edit past predictions; add rows.
- The tests in `lab-models/tests/` are fixed: changing them after seeing results is tuning to the test. The reference solution lives outside the repo, in `AI4DATA/`.
- `demo/dim_clientes_copilot.sql` must be a real copilot output frozen from the rehearsal, never hand-written.
- Speaker notes: Spanish, first person, Carlos's spoken voice, end with the bridge to the next slide, stage directions in `<p class="dir">[…]</p>`, comprehension checks marked `¿?`.
- Students run everything with `uv run` from the repo root, one line per command. Python via uv.
- No network at runtime in the deck. Projector rules: text ≥ 28px on the 1920×1080 stage, labels ≥ 20px, keep the bottom 140px free.
- Never cut `rojo`, `lab-capa`, `sus-tests` or `mas-rapido`.

## Publishing
Same as session 04: `uv run herramientas/publicar.py <path to h1sort-website>` from the repo root, then build, PR and merge in h1sort-website (`public/ai4data/05/`).
