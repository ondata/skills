# Video for difensore-civico-ti-scrivo - AINOP case

Short explainer video (Italian, 16:9) that shows how the skill works on a real case: AINOP (MIT), from a map you cannot download to CSV, then from a non-commercial licence to CC BY 4.0. Built with HyperFrames. Working folder: `tmp/video-difensore-civico/` (git-ignored); facts and storylines in `tmp/video-difensore-civico/STORYLINES.md`. The previous plan in this file (cup-cig 0.18) was fully done and shipped; it stays in git history.

## Phase 1 - Story
- [x] Pick the real case → AINOP (user, 2026-12-13); facts verified against the case folder in `ondata/attivita` and on dati.gov.it (CC BY 4.0, 22 files, 13/12/2026)
- [x] Three storylines → `STORYLINES.md`
- [x] User picks one storyline → A «Dalla mappa al CSV» (user, 2026-12-13)
- [x] Write `SPEC.md` (shots by frame, numbers for every adjective, banned defaults) → verify: every on-screen claim traces to a fact in `STORYLINES.md`

## Phase 2 - Assets
- [x] Real material: AgID note 0009883/2026 crops (header, subject, licence paragraph; no signature, no addressee name); map from 98.252 real bridge coordinates (MIT CSV via Internet Archive, 01/06/2026; dati.mit.gov.it returned 503 on 13/12); four real CSV rows
- [x] Skill interview and PEC text as the skill would produce them (scenes 3-6)
- [x] Music generated with `gemini-api music` (Lyria 3.5, user's suggestion): user picked A, `assets/music/proposta-a.mp3`, 70,9 s (2026-12-13)
- [ ] Sound effects → none for now (no free source configured)

## Phase 3 - Build
- [x] `hyperframes init` in `tmp/video-difensore-civico/video/`; preview at http://localhost:3002/#project/video
- [x] 11 scenes, onData DESIGN.md as base → `check`: 0 errors, 1 warning kept (see REVIEW.md)
- [x] `snapshot --review`, two P0 fixed, `REVIEW.md` written

## Phase 4 - Approve and render
- [x] Studio preview to the user → approved with revision 2 (problem label, bridge scene to the skill and the CAD)
- [ ] Silent render → `gemini-api analyze` cue sheet → regenerate music with Lyria on the real video; user picks A or the new track
- [x] Render MP4 1920×1080 30 fps → `renders/difensore-civico-ainop-v1-musica-a.mp4`, 68,0 s, 18,4 MB, H.264 + AAC; audio −12,1 LUFS, true peak −1,1 dBTP (measured with ffmpeg, not listened)
- [ ] Decide where it goes (repo release, README, social) → verify: user decision. Format fixed at 16:9 (user, 2026-12-13); a vertical cut can come later

## Open questions
- Usage note to HeyGen: already sent once on 2026-12-13, before the user answered; do not send it again unless asked
- DCD note excerpt: crop the signer's name, keep the AGID header and the protocol so it reads as signed by AgID (user, 2026-12-13)

---

# datawrapper - verify, rewrite and extend the skill

Trigger: in December 2026 Datawrapper documented every setting of its 27 visualization types (https://www.datawrapper.de/developer/visualizations, one page per type, also as `<type>.md` and `<type>.json`). Goal (user, 2026-12-23): not only check the skill, but extend it, write it better, and make it guide the search for how to build a chart. Branch: `fix/datawrapper-official-schema`, off `main`.

## Findings (2026-12-23, read-only checks: schema, API with the key; no chart created)
- Wrong, verified: `d3-bars` is plain bars (grouped is `d3-bars-grouped`); donut is `d3-donuts`; basemap `usa-states` does not exist; `world` has no `ISO_A3`/`ISO_A2` key; `/v3/themes/default-2018-v2` returns 404 (`/v3/themes/datawrapper?extend=true` works, same 9 gradients)
- Contradicts the schema: `y-grid` is `on`/`off`/`ticks`, not a boolean; `thick` is for bars, `sort-by` for columns, neither for lines; locator zoom goes to 22, not 15
- Not in the schema, not tested: `custom-colors` (documented: `color-category.map`), colorscale `gradient`, tooltip `fields`, styles `dw-white`/`dw-dark` (documented: `dw-gray`), `strokeWidth: 0`, annotation ids not 10 characters long, ISO dates in text annotations. `visualize` is open in the schema (except `locator-map`), so absent does not mean broken
- The schema does not cover: marker objects in the locator map `/data`, which `axes` keys each type needs. Here the hand-written references keep their value
- Not completed: list of locator map styles from the theme (lookup came back empty)

## Phase 1 - Live tests
- [x] First round (2026-12-23, ok from the user), judged on exported PNGs:
  - numeric basemap keys (`COD_REG`) leave the map all grey with no error, unless the key column is declared text: `data.column-format.<col>.type = "text"`; with `NUTS_ID` or `DEN_REG` it works as is
  - `describe.number-append` did not show in lines or grouped bars; `data.column-format.<col>.number-append` and formats such as `0.0 %` in `y-grid-format`/`value-labels-format` do (lines)
  - `y-grid: true` removes the grid lines: use `"on"`
  - `custom-colors` still works on lines, though undocumented; prefer `color-category.map`
  - short annotation ids, `strokeWidth: 0` and ISO dates in text annotations render fine on lines
  - colorscale renders without `gradient`; PNG export works without publishing
  - the API stores properties it ignores: reading metadata back proves nothing, only the image does
- [x] Tooltip on choropleth, symbol map and scatter: works, set only by API and read with a real mouse (2026-12-23). `tooltip.fields` is ignored, although the official guide shows it; names come from `columnNameToVariable`
- [x] Colors: `palette` alone does nothing; `color-category.map` needs `color-by-column` on bars; `custom-colors` still works on bars and grouped bars
- [x] Locator styles: `dw-white` works (undocumented), `dw-gray` equals `dw-light`, `dw-dark` falls back to `dw-light`
- [x] `dual-axis` and `waterfall`: documented, refused by the API with this account
- [ ] Test drafts to delete after the user has seen them: zIVib, 7f73T, 0fZPo, AHkkQ (in `ondata`) and the «PROVA SKILL» ones in the personal archive (tnNkY, mgKPo, ZUkR3, zWA07, FHlUC, 38mQE, W73M9, Mg3Pc, OCJjc, hzKqy, RGGLS, 8ifrm, oKFoT, G2ivy, b4Z8n, jIBxn, Qg0It, qxKYN, Vl6uj, IN1Ak, Mijwr, qfCFI). plus rIj8b. Keep online, for Datawrapper: 6MAa7, u8GZB, 9NHNq. AHkkQ: region names added to the data and tooltip fixed

## Phase 2 - Rewrite SKILL.md
- [x] Guided path, all 27 types, live lookup, links to the machine-readable docs → verified: no type missing; loop run from scratch on `d3-dot-plot` and `d3-range-plot`, right at the first try
- [x] No copy of the schema in the repo

## Phase 3 - References and resources
- [x] `chart.md` split into data-and-axes, colors, annotations, tooltips → verified: every property in the full JSON examples is in the official schema
- [x] `choropleth-map.md` and `locator-map.md` fixed, Italian basemaps added → keys read from `/v3/basemaps`
- [x] `curl` on a single line everywhere → verified with grep
- [x] `scripts/check_chart.py` → verified on a broken draft (5 errors found) and on good ones
- [x] `evals/datawrapper` created; test-02 variant run by a fresh agent (chart rIj8b), gaps fixed
- [ ] Run the other eight prompts

## Phase 4 - Ship
- [x] LOG.md, README, eval dashboard
- [x] Commit, push, PR (2026-12-23)
- [ ] Report to Datawrapper: draft in `tmp/datawrapper-segnalazione/email.md`; no public issue tracker for the API, they ask to write to support@datawrapper.de → Gmail draft created in ondata.it on 2026-12-23, the user sends it

## Open questions
- none
