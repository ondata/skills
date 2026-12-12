# ANAC Pubblicità Legale (PVL): the only live per-CIG lookup

Every other source on the CIG side is a bulk download. The **Piattaforma di Pubblicità a
Valore Legale** — where notices have been published since 2024, replacing the old
channels — has a **live searchable API**, and its free-text search accepts a CIG.

Access it through the `anac-pl-pp-cli` CLI (`--agent` gives JSON + non-interactive mode):

```bash
anac-pl-pp-cli cerca --query B972725FF4 --size 3 --agent   # find the notice for a CIG
anac-pl-pp-cli avvisi get <idAvviso> --agent               # full structured detail
anac-pl-pp-cli avvisi cronologia <idAvviso> --agent        # corrections over time
anac-pl-pp-cli tipologie list                              # the 12 notice templates
```

### Why it is worth a round trip

| What you get | Available elsewhere? |
|---|---|
| **link to the tender documents** (`documenti_di_gara_link`) | **no** — unique to this source |
| history of a notice's corrections | **no** |
| deadline for receipt (`termine_ricezione`), estimated lot value | no |
| CPV **with its Italian description**, lot description | code only, elsewhere |
| framework agreement / dynamic purchasing / e-auction flags | no |
| CIG per lot, contracting authority `codice_fiscale` | yes — and that is your join key |

The detail is eForms-shaped: one object per lot, each carrying `cig`, `cpv`,
`descrizione`, `valore_complessivo_stimato`, `termine_ricezione`, `natura_principale`,
`luogo_istat` and the documents link.

### Coverage and limits — verified

- **Starts in 2024.** A 2018 CIG returns nothing; 2025-2026 CIGs resolve. This makes PVL
  and **SCP-MIT complementary in time**, not alternative: SCP-MIT up to 2023, PVL from
  2024 on.
- **Below-threshold notices are included** — template `8a` "Affidamenti diretti sotto
  soglia" (scheda `AD3`) returns results. Do not assume this source is above-threshold only.
- **Not every CIG has a notice.** Of four CIGs tested, two resolved; one was pre-2024 and
  one — a small direct award — simply has no published notice. Absence here is not
  evidence the CIG does not exist: check the ANAC datasets.
- **No CUP anywhere in the payload.** The CIG↔CUP bridge remains the `cup` dataset.
- **`luogo_istat` here is not always a code.** Despite the name, it carries either a
  9-digit code (`003015146`) or the **municipality name in plain text** (`FIUMINATA`,
  `AMATRICE`): 8 notices out of 9 inspected returned the name. Test the value before
  parsing it, and do not feed it to a numeric join. Use `smartcig` / `cig` when you need a
  reliable code.

> `anac-pl-pp-cli sync` keeps a local SQLite copy for offline work, and `search-local` queries it
> without network. Useful when iterating over many CIGs.

### All the notices of one supplier — and when the list is complete

`affidamenti` flattens the award notices into one row per lot and winner, with
`cf_aggiudicatario` beside the contracting authority, amount, CIG and CPV:

```bash
anac-pl-pp-cli affidamenti -q 02066400405 --size 50 --pages 46 --csv > affidamenti.csv
```

Two traps, both silent:

- **With `--query` the service sorts by relevance, not by date**, and ignores `--sort-field`.
  A few pages are neither the newest nor the oldest notices, so the oldest date among them
  says nothing about where the list starts. Read the total first (`cerca ... --json` →
  `count`; 2.288 for the P.IVA above on 2026-12-12), then fetch `count / size` pages, rounded up.
- **The free-text match is not a filter on the winner.** A P.IVA also hits notices where it
  appears elsewhere: among the first 50 rows for `02066400405`, at least one carried another
  company's CF in `cf_aggiudicatario`. Keep only the rows whose `cf_aggiudicatario` matches.

PVL starts in 2024 and not every award has a notice. For earlier contracts, and to check
whether the list is complete, filter ANAC `aggiudicatari` by `codice_fiscale`
(`anac-lifecycle.md`).
