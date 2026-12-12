# cup-cig — verify pending work, PVL by supplier, ship together

Branch: `fix/cup-cig-pvl-cli-and-pending` (off `main`). Prompted by aborruso/anac-pl-pp-cli#43.

## Phase 1 — Verify the uncommitted October work
- [x] OpenCUP Basic Auth vs `x-ibm-*` headers → verify: both 200, `cmp` identical (2026-12-12)
- [x] `CUP_IN_RELAZIONE` recipe → verify: returns `B48E21000140001` / FUSIONE in ~6 s
- [x] API lacks relation fields, `NUMERO_CUP_COLLEGATI` 0 → verify: on `B48E21000140001`
- [x] `soggetto privato` fills name and CF → verify: 536.163 both on today's mirror (519.470 on 2026-10-19, dated in the text)
- [x] Revoked-CUP page reachable → verify: HTTP 200
- [x] ANAC `cup` placeholders → verify: 1.938.678 `ND` of 7.331.045 (26%), 27.489 zeros, on the 2026-12-03 dump, streamed
- [x] `SOSTITUITO` role also exists (59 rows) → noted in `opencup.md`

## Phase 2 — PVL: CLI name and supplier search
- [x] `anac-pl` → `anac-pl-pp-cli` in SKILL.md and `anac-pvl.md` → verify: `cerca`, `avvisi get`, `avvisi cronologia`, `tipologie list`, `search-local` all run
- [x] `--query` sorts by relevance → verify: `count` 2288 on 02066400405; CLI help states it
- [x] `affidamenti` free text also matches other CFs → verify: row with CF 06188330150 in the first 50
- [x] Recipe in `anac-lifecycle.md` → verify: exact command on the full dump, streamed, 47 s, 2.961 rows; join tested on the 2026-07 increments; output deleted

## Phase 3 — Cleanup and ship
- [x] `tasks/todo.md` rewritten; SCP/padigitale proposal dropped (LOG 2026-10-19 says left out); memory updated
- [x] LOG.md entry, skill version 0.18
- [x] commit, push, PR

## Notes
- Disk `/` was at 100% (238/251 GB) before this session: dumps streamed, never saved; scratch emptied
