# OpenCUP: Project Metadata

**Base URL:** `https://api.sogei.it/rgs/opencup/o/extServiceApi/v1/opendataes/cup/{CUP}`
**Auth:** IBM API headers (`x-ibm-client-id`, `x-ibm-client-secret`) — HTTP Basic (`-u "$ID:$SECRET"`) works too, byte-identical response, verified 2026-10-10

### Look up a single CUP

```bash
curl -sS -X GET "https://api.sogei.it/rgs/opencup/o/extServiceApi/v1/opendataes/cup/J87G22000360002" -H "x-ibm-client-id: ${OPENCUP_API_CLIENT_ID}" -H "x-ibm-client-secret: ${OPENCUP_API_CLIENT_SECRET}" -H "Accept: application/json" | jq '.results[0]|{cup:.CUP, anno:.ANNO_DECISIONE, stato:.COD_STATO_PROGETTO, soggetto:.DESC_SOGGETTO, settore:.DESC_SETTORE_INTERVENTO, area:.DESC_AREA_INTERVENTO, importo:.IMPORTO_COSTO_PROGETTO, regione:.LOC_REGIONI}'
```

### Look up a list of CUPs

Given a file `cups.txt` (one CUP per line):

An unknown CUP returns an **empty body**, which makes `jq` fail — so a list loop must
guard against it, or one bad code kills the run:

```bash
while IFS= read -r cup; do echo "=== $cup ==="; curl -sS -o /tmp/cup.json -X GET "https://api.sogei.it/rgs/opencup/o/extServiceApi/v1/opendataes/cup/$cup" -H "x-ibm-client-id: ${OPENCUP_API_CLIENT_ID}" -H "x-ibm-client-secret: ${OPENCUP_API_CLIENT_SECRET}" -H "Accept: application/json"; [[ -s /tmp/cup.json ]] && jq '.results[0]|{cup:.CUP, stato:.COD_STATO_PROGETTO, soggetto:.DESC_SOGGETTO, settore:.DESC_SETTORE_INTERVENTO, importo:.IMPORTO_COSTO_PROGETTO}' /tmp/cup.json || echo "not found"; done < cups.txt
```

### Look up by owner entity — the second key, and it paginates

The API's entire query surface is **two keys** — a CUP and a titolare's **codice fiscale**; no other field can be a predicate. The titolare key returns that entity's CUPs.

**It is the CF, not the P.IVA.** The two differ for most large bodies, and the wrong one returns an
empty body rather than an error — Regione Lombardia answers nothing to `12874720159` and everything
to `80050050154`. The unresolved example in the vendor documentation is the same mistake.

Pagination works but is **undocumented**: `itemsPerPage` and `numeropagina`.

```bash
curl -sS -X GET "https://api.sogei.it/rgs/opencup/o/extServiceApi/v1/opendataes/soggettotitolare/80050050154?itemsPerPage=50&numeropagina=2" -H "x-ibm-client-id: ${OPENCUP_API_CLIENT_ID}" -H "x-ibm-client-secret: ${OPENCUP_API_CLIENT_SECRET}" -H "Accept: application/json" | jq '{totcount, CurrentPage, numpages, results: (.results|length)}'
```

Response: `{totcount, CurrentPage, numpages, results[]}` — the same full per-CUP records, in a
pagination envelope. Default page size is 10; `itemsPerPage` raises it up to **10.000**, and a
larger value is silently clamped there.

| Behaviour | What it means for you |
|---|---|
| Pages tile the window exactly | at `itemsPerPage=2000` the five pages return 10.000 distinct CUPs, no overlap, no gap — within one page size you can loop `numeropagina` without deduplicating |
| **`totcount` saturates at 10.000** | attributed by the source to an Elasticsearch limit. Below it, it is the entity's project count; at exactly `10000` read it as «≥ 10.000» |
| `numpages` is `ceil(totcount/itemsPerPage)` **on the saturated count** | above the cap it is a floor, so a loop that stops at `numpages` stops early believing it is done |
| Overshooting `numpages` does not error | HTTP 200 with a full page labelled `CurrentPage: 1` — a loop that runs long collects duplicates instead of stopping |
| The retrievable window depends on `itemsPerPage` | repeating the identical call returns the identical set; **changing `itemsPerPage` returns a different 10.000**. For Regione Lombardia the windows at 2.000, 10.000 and 20.000 union to 18.872 distinct CUPs — so several passes at different page sizes, deduplicated by `CUP`, do get past the cap |
| Unknown CF → HTTP 200 with an empty body | same guard as for CUPs |

So the route now serves two questions: the entity's project count up to the cap, and — for an
entity **under** the cap — its complete set in a single call with `itemsPerPage` set to `totcount`.
Above the cap it can only sample, and that is where the mirror wins. Note the volume: a
10.000-record page is ~28 MB, so write it to a file and project the fields you need, never inline
it. `PIVA_CODFISCALE_SOG_TITOLARE` is not the mirror's sort key either, so filtering on it there
costs a full scan rather than row-group pruning — still one query, just not the cheap kind.

### What the response actually contains

The record is wide — the example above projects a handful of fields out of it. The ones worth
knowing:

| Field | Why it matters |
|---|---|
| `CF_PIVA_SOGGETTO` | fiscal code of the owning entity — the join key to every other source |
| `COMUNI`, `PROVINCE`, `REGIONI` | territorial codes (**see the vintage warning below**) |
| `LOC_COMUNI`, `LOC_PROVINCE`, `LOC_REGIONI` | the same, as names |
| `IMPORTO_COSTO_PROGETTO` / `IMPORTO_FINANZIAMENTO` | total cost vs funding — not always equal |
| `NUMERO_CUP_COLLEGATI` | linked projects: the master/collegati graph only. It stays `0` on substitutions, mergers and splits, which the API does not expose at all — those live in the bulk's `CUP_IN_RELAZIONE` |
| `DESC_NATURA`, `DESC_TIPOLOGIA_INTERVENTO`, `DESC_SETTORE_INTERVENTO`, `DESC_SOTTO_SETTORE_INTERVENTO`, `DESC_CATEGORIA_INTERVENTO` | the CUP classification already decoded — no need to parse the code |
| `DATA_GENERAZIONE` | when the CUP was issued (`YYYYMMDDhhmmss`) |
| `CF_BENEFICIARIO` | masked (`****`) when it is a natural person |

There is **no CIG here**: OpenCUP describes the project, not its tenders.

> **OpenCUP's territorial codes lag behind ANAC's.** For CUP `J87G22000360002` the field
> `COMUNI` is `111067` — Sanluri's code from 28/04/2016 to 01/01/2026 — while its current
> code is `117015`. Do not compare these codes with ANAC's without resolving both at a
> date, or the same municipality will look like two.

### Error behaviour

- **Unknown CUP → HTTP 200 with an empty body** (0 bytes), not a 404 and not an empty
  result set. `jq` fails on it. Check the body length before parsing:

```bash
[[ -s /tmp/out.json ]] && jq '.results[0]' /tmp/out.json || echo "CUP not found (empty body)"
```

- **Missing or wrong credentials → HTTP 401** with `"Invalid client id or secret."`

### OpenCUP as the dispatcher

Because it is the **registry** and not a monitoring system, OpenCUP is the one neutral entry
point: it answers regardless of how the project is financed, and two of its fields tell you
where the monitoring data will be:

| `DESC_TIPO_COPERTURA` | `DESC_STRUMENTO` | Monitored in |
|---|---|---|
| `COMUNITARIA` (alone or combined) | names a PNRR mission/component, e.g. «MISSIONE 4 ISTRUZIONE E RICERCA COMPONENTE 1» | **ReGiS** |
| `COMUNITARIA` | no PNRR mission | **cohesion** → OpenCoesione |
| `STATALE`, `REGIONALE`, `ALTRA PUBBLICA` | an ordinanza, a «PIANO TRIENNALE OO.PP.», a «PIANO OPERE PUBBLICHE», or `ASSENTE-` | **MOP**, if monitored at all |

**Treat it as a hint that orders your queries, not as a verdict.** Nationally funded projects
routinely sit in **no monitoring system at all** while still having tenders in ANAC — so when
the question is "which tenders", go to ANAC `cup` directly and skip the dispatch entirely.

### Coverage: is every CUP here?

Almost — but not quite, and the exceptions matter more than their number. A handful of
well-formed CUPs do not resolve. Beware of concluding otherwise from a quick check: the
failures are rare enough that **a small sample will tell you "always"**, so test coverage on a
full set or not at all.

OpenCUP is the **registry**, while MOP, ReGiS and OpenCoesione are *monitoring* systems each
holding only their own share: absence from those says nothing, absence from OpenCUP is rare
and worth investigating rather than accepting.

### A CUP can be replaced — look for the code it superseded

This is the first thing to check when a well-formed CUP does not resolve. Projects get
merged or re-registered, and the **new code supersedes the old ones**, which stop being
published while surviving in documents and datasets. Publication decrees state it plainly:

> «SISMA 2016 – Ordinanza Speciale … **CUP: B48E21000140001 (già B17H21003520001 –
> B47H21004700001)**»

Verified: `B48E21000140001` is in OpenCUP, both superseded codes are not — **although ANAC
still holds their CIG**, because the tenders were run under the old codes.

**Recipe — from a dead CUP to the one that replaced it, in one query.** No documents needed: scan
`CUP_IN_RELAZIONE` on the mirror. About 6 seconds over HTTP, nothing downloaded.

```bash
duckdb -c "SELECT CUP, CUP_IN_RELAZIONE, RUOLO_IN_RELAZIONE, DESC_TIPO_RELAZIONE FROM 'https://data.source.coop/ondata/opencup/progetti.parquet' WHERE CUP_IN_RELAZIONE LIKE '%B17H21003520001%';"
```

The column is NULL for all but 5.173 rows, so it compresses hard and the full scan stays cheap —
but it *is* a full scan, not a row-group lookup: `CUP_IN_RELAZIONE` is not the sort key.

Practical consequences:

- a "missing" CUP may be a **predecessor**: run the query above, or search the source documents
  for `già <CUP>`, before concluding anything;
- source files often keep both, sometimes in the **same cell** (`X – Y – Z`), so splitting a
  multi-code cell by pattern can turn one project into three;
- historical CUPs remain the right key for the tenders of their own era.

The mechanism is codified: Delibera CIPE 63/2020 calls it «sostituzione» — the object, purpose,
location or perimeter of the intervention changes substantially, the original CUP is revoked and
a new one issued, and the titolare can change with it. **Neither the API nor the portal publishes
the revoked code**, because both carry only active and closed CUPs; the revoked and cancelled ones
live in a separate file in the open data section — verified 2026-10-10: `B17H21003520001` is there,
with `STATO_PROGETTO` `REVOCATO`, and so are five of the other codes that resolved nowhere else.
That file's own header is unusable, see the warning below.

**The «superseded by» chain does exist in the bulk, and only there.** In the 2026-10-05 snapshot
5.173 CUPs carry `CUP_IN_RELAZIONE`, each with `RUOLO_IN_RELAZIONE` (`SOSTITUISCE`, or `SOSTITUITO` on the few records that point the other way) and
`DESC_TIPO_RELAZIONE` (`SOSTITUZIONE`, `FUSIONE`, `SCISSIONE`) beside it: `B48E21000140001` holds
`B17H21003520001;B47H21004700001;` with `FUSIONE`. The API response carries **none of those three
fields**, and `NUMERO_CUP_COLLEGATI` stays `0` on cases of all three types — while it does report
the *other* link, master and collegati, correctly (two CUPs with `CUP_MASTER` set answer with the
right master and 3 and 10 linked). So the substitution relation is bulk-only; the master/collegati
graph is in both.

This explains only part of the unresolved codes. For the rest no explanation was found, and
some have suspicious shapes (`G27B18000000000`) — transcription errors that still pass a
format check, since the format says nothing about whether the code was ever issued. When it
happens, the OpenCUP **web page answers «non disponibile» too**, so it is not an API-only gap
and re-querying will not help.

One documented caveat from the source itself: not all project natures are said to be published
as open data — some PNRR service-acquisition projects supposedly have no CUP here. **This
appears superseded**: PNRR service-acquisition CUPs do resolve, nature «ACQUISTO O
REALIZZAZIONE DI SERVIZI» included.

### Without API credentials (web page fallback)

The project page at `https://opencup.gov.it/portale/progetto/-/cup/{CUP}` is publicly
accessible but returns HTML. Use a browser or a headless fetch tool for scraping.

---

## Parquet mirror on Source Cooperative — query it without downloading

**This is now the fastest way to ask anything set-wide**, and it needs neither credentials nor a
download. onData publishes a faithful Parquet conversion of the bulk archive; DuckDB reads it over
HTTP with range requests, pulling only the row groups it needs.

Base: `https://data.source.coop/ondata/opencup/`

The base URL is the HTTPS face of an **S3 bucket**: cloud URI `s3://eu-central-1.opendata.source.coop/ondata/opencup/`, endpoint `data.source.coop`. The HTTPS form used throughout this file is the verified recipe here; the `s3://` URI is the documented cloud address for tools speaking the S3 protocol. The mirror's own [README](https://source.coop/ondata/opencup/README.md) documents layout, examples and provenance — read it before trusting an aggregation.

Two structural facts worth knowing. `CUP` is a **true primary key** in `progetti`, and all four
files cover the same projects — none is a subset of another, so a CUP missing from one is a
finding, not a coverage gap. And each file is **sorted on its own access key**, so a lookup
reads one row group instead of the file: this is why 1.000 CUPs cost barely more than 10.

**The cost of a query here is the number of round-trips, not the bytes.** Filter on the sort
key and it is nearly free; filter on anything else and the reader must check every row group's
statistics — still one query, seconds instead of milliseconds. Write the `WHERE` accordingly.

| File | Sorted by | Content |
|---|---|---|
| `progetti.parquet` | `CUP` | the projects archive, one row per CUP |
| `localizzazione.parquet` | territory, then `CUP` | CUP × territory |
| `fonti-copertura.parquet` | `CUP` | CUP × funding source |
| `soggetti.parquet` | name | titolare × richiedente pairs |

**Wildcards do not work over plain HTTP** — `.../opencup/*.parquet` fails. Name the file you
want; `_manifest.json` at the same base URL lists them, and is the only way to enumerate the
product programmatically.

```bash
# one CUP, straight out of the big remote file — filter on the sort key, so it is cheap
duckdb -c "SELECT * FROM 'https://data.source.coop/ondata/opencup/progetti.parquet' WHERE CUP = 'J87G22000360002';"

# set-wide question the API cannot answer at all: projects in a municipality
duckdb -c "SELECT count(*) FROM 'https://data.source.coop/ondata/opencup/localizzazione.parquet' WHERE CODICE_COMUNE = '082053';"

# join two remote files: cost quartile in Rome
duckdb -c "SELECT quantile_cont(p.COSTO_PROGETTO, 0.75) FROM 'https://data.source.coop/ondata/opencup/localizzazione.parquet' l JOIN 'https://data.source.coop/ondata/opencup/progetti.parquet' p USING (CUP) WHERE l.CODICE_COMUNE = '058091';"
```

Every file carries provenance and caveats in its own Parquet metadata — read them before trusting an
aggregation:

```bash
duckdb -c "SELECT key::VARCHAR, value::VARCHAR FROM parquet_kv_metadata('https://data.source.coop/ondata/opencup/localizzazione.parquet');"
```

**What it is and is not.** A faithful conversion — no column renamed, no value altered, no row
dropped — of the **2026-08-06 snapshot**. It is therefore *older than the API*: a CUP registered
after that date is in the API and not here. Use it for set-wide work, use the API for freshness.

**Five traps, all preserved from the source:**

- `localizzazione` is **1:N and carries no percentage shares**: a project can span several
  territories, so summing project costs by municipality counts it more than once, and there is
  no legitimate way to apportion it — the source publishes no split;
- when a project is supra-municipal the territorial codes are **`-1`** and the labels become
  `TUTTI` (comune) / **`TUTTE`** (provincia, regione) — note the gender, a filter on
  `PROVINCIA = 'TUTTI'` returns nothing at all. Not every row reaches an actual municipality,
  and `-1` **survives a cast to integer**, so it slips into joins unnoticed;
- **all codes are strings**: most province and municipality codes start with a zero, `021108` is
  not `21108`; same for the ATECO hierarchy, where `47.8` is a level and not a decimal;
- **not every project is in Italy** — filter by country too, or a per-region sum silently drops
  the ones abroad;
- `soggetti` is **not one row per body**: it pairs titolare with richiedente, so joining on
  `SOGGETTO_TITOLARE` **multiplies rows** — deduplicate with
  `SELECT DISTINCT * EXCLUDE (SOGGETTO_RICHIEDENTE)` before attaching anything to a project.

### API vs mirror — which one, and why

Compare **equal work**, not equal calls.

For a single CUP the two are equivalent, and for a single titolare call the API is even faster.
Everything else is decided by three asymmetries:

- **the API's cost is linear and unavoidable** — it pays its per-CUP latency once per CUP,
  always, so a list of a thousand codes takes hours;
- **one SQL query is nearly flat** between ten CUPs and a thousand, because the file is sorted
  by `CUP` and DuckDB prunes row groups from the Parquet statistics;
- **parallelising the API buys nothing**: the gateway serialises per credential, so ten
  concurrent calls take as long as ten sequential ones. This is the one that surprises people.

Add that aggregation is not expressible at all — no filters, no listing, no grouping — and the
rule falls out: for a **list of arbitrary CUPs** break-even sits around **ten codes**, and past it
the gap only widens.

A titolare's set is the one case that splits three ways:

- **under 10.000 CUPs** → one API call with `itemsPerPage` set to `totcount` returns the complete
  set, and it is fresher than the mirror;
- **at the 10.000 cap** → the API can only sample. Several passes at different page sizes get past
  it, but the mirror answers exactly and in one query;
- **any aggregate, any filter that is not the CF** → mirror, always.

**One CUP, or one titolare under the cap, and freshness → API; any other set, or any aggregate →
mirror.**

## Bulk open data — the whole archive, no credentials

The API answers one CUP at a time. The **Parquet mirror above** answers set-wide questions without a
download and should be tried first; reach for the raw archive when you need the source files
themselves, a snapshot fresher than the mirror, or the XML variant. No authentication, no rate limit,
plain HTTP.

**Index page:** `https://www.opencup.gov.it/portale/web/opencup/accesso-agli-open-data`

Files live in Liferay's document library, so URLs carry a UUID:
`https://www.opencup.gov.it/portale/documents/{groupId}/{folderId}/{Name}.zip/{uuid}`.
The `?t=…` query string on the page links is a cache-buster — **drop it**, the URL works
without it.

### By entity — the four that matter

Sizes are orders of magnitude, to decide whether a download is worth it at all:

| File | Size | URL (append to `https://www.opencup.gov.it/portale/documents/21195/299152/`) |
|---|---|---|
| `OpendataProgetti.zip` | GB-scale | `OpendataProgetti.zip/7384382b-679a-0380-c750-ce40779b59d7` |
| `OpendataLocalizzazione.zip` | hundreds of MB | `OpendataLocalizzazione.zip/ac230d13-23a0-5929-8778-d34c21c9a7a4` |
| `OpendataFontiCopertura.zip` | hundreds of MB | `OpendataFontiCopertura.zip/229bb5a8-cb28-cb64-dfd8-44ebac4b3693` |
| `OpendataSoggetti.zip` | a few MB | `OpendataSoggetti.zip/411e1e80-bce0-d085-bb96-b8036deb590f` |

`Progetti` holds the registry details — the bulk equivalent of what the API returns per CUP.
`Localizzazione`, `FontiCopertura` and `Soggetti` are the 1:N satellites, and they are the
answer to questions the API cannot serve set-wide (which CUPs are in municipality X, which
are funded by instrument Y). Note the asymmetry: `Soggetti` is three orders of magnitude
smaller than `Progetti` — it is the entity registry, not one row per project.

### Everything in one file, and the regional splits

| File | Size | URL |
|---|---|---|
| `OpendataComplessivo.zip` | **the largest of all** | `documents/21195/299152/OpendataComplessivo.zip/e2ed40f1-54ef-9a36-6d49-a1349175e500` |

Also published per macro-area, in **two formats** — `OpendataCsv{Area}.zip` and
`OpendataXml{Area}.zip`, with `{Area}` ∈ `Centro`, `Isole`, `NordEst`, `NordOvest`, `Sud`.
Their UUIDs are on the `dettaglio-opendata-{centro|isole|nord-est|nord-ovest|sud}` pages;
scrape the `href` rather than hardcoding, they change when the file is republished.

### Companion files you will need

| File | What for | URL (under `.../documents/21195/0/`) |
|---|---|---|
| `Tabelle+decodifica+classificazioni+opencup.zip` | decode the classification codes (settore, sottosettore, categoria, natura) | `Tabelle+decodifica+classificazioni+opencup.zip/ab457d6b-ae2c-8aef-697c-9abfd2e5a914` |
| `Metadati.xlsx` | field-by-field record layout | `Metadati.xlsx/379fbe11-e297-c7a9-ebe9-567d911e12a5` |
| `Opendata+xsd.zip` | XSD schema of the XML variant | `Opendata+xsd.zip/5c72365b-3949-4716-82cb-3c4d74eec8ae` |

Plus thematic extracts, all one-off snapshots — not kept in step with the main archive:
`File+CUP+opencup+pnrr_PNRR+febbraio+2024_1.zip` (PNRR, Feb 2024),
`Dataset-progetti-emergenza-covid-al-30.04.2021.zip`, `Incentivi+ad+unità+produttive.zip`,
`Zone+franche+urbane+-+OpenCUP.rar`.

### Revoked and cancelled CUPs — the only place they are published

`https://www.opencup.gov.it/portale/web/opencup/elenco-cup-revocati-e-cancellati` links
`Revocati_Cancellati_Csv_.zip` (9 CSVs, ~840 MB unzipped) and an XML twin. It is republished with
the monthly batch — same `Last-Modified` day as the four archives. **This is the only published
home of a revoked code**: neither the API, nor the portal, nor `progetti` carries it. When a
well-formed CUP resolves nowhere, look here before concluding it never existed, and read
`STATO_PROGETTO` (4th field) to tell `REVOCATO` from `CANCELLATO`.

⚠ **Its header does not match its rows, so it cannot be loaded as it stands.** The header names 71
columns, the rows carry 68 values, and the drift starts around column 26, not at the end — the XML
has the same defect, with values under the wrong tags (`<FLAG_TIPO_GENERICO>23-APR-2013</…>`). Read
with its own header, DuckDB discards every row. Still true in the 2026-10-05 release, reported to
the source and unfixed. Workaround: read each line as a single string and split by position, which
is safe only for the fields **before** the drift — CUP, descrizione, anno, stato are fields 1 to 4.

### Practical notes

- **Update cadence**: the four entity files and `Complessivo` always carry the same
  `Last-Modified` day, so they are republished as one batch. Check it with `HEAD` before
  re-downloading — it is the only freshness signal, there is no changelog and no version in
  the filename.
- `HEAD` works and `Content-Length` is honest, so you can size a download before starting it.
- A browser `User-Agent` is safer than curl's default on this portal, as with ANAC.
- **Not verified here**: the contents of the archives — encoding, delimiter, column names,
  whether one zip holds one CSV or many. Inspect before writing a loader, and expect the
  Italian-portal defaults (latin-1, `;`, comma decimals) until proven otherwise.
- The bulk archive is a **different vintage from the API**: it is a periodic snapshot, so a
  CUP registered after the last publication date is in the API and not in the zip.

