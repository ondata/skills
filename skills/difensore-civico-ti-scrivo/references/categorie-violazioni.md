# Violation categories — Difensore Civico per il Digitale

Use this file during Step 2 to identify the applicable category, and during Step 3 to pull
legal arguments and adaptable Italian language into the complaint.

Categories are not mutually exclusive — a single case can combine several.

These categories are a **non-exhaustive subset**. The CAD is a wide-ranging code and art. 17
co. 1-quater opens the DCD to *any* digitalization-norm violation. If a case does not map to
a category below but is a genuine breach, draft the complaint anyway, citing the relevant CAD
article (or other norm) directly — do not force-fit it into the nearest category.

## Category disambiguation

| Scenario | Category |
|---|---|
| Data published but in non-machine-readable format (PDF, HTML, map) | **A** |
| Data nominally published but technically inaccessible (CAPTCHA, broken API, mandatory login) | **B** |
| Data published but with a restrictive or missing license | **D** |
| Data completely absent from the catalog | **G** |
| Formal reuse request sent and unanswered past 30 days | **E** (requires delivery proof) |
| Formal reuse request refused with a motivated denial (e.g. "too burdensome", "we would have to create the document") | **E**, *motivated refusal* variant — but see the remedies there |
| FOIA (accesso civico, D.Lgs. 33/2013) unanswered or refused | **Not the DCD** — riesame to the RPCT, then TAR (see *Wrong channel* in SKILL.md) |
| Prior DCD complaint unacted on | **F** (requires prior protocol number) |
| Entity's data in the IPA registry is outdated, wrong, or never verified (wrong/missing PEC or email, dead domain) | **H** |
| Site/service blocks access by geographic origin of the IP (e.g. unreachable from abroad) | **I** |

A and B can overlap — cite both if wrong format AND access barrier coexist.
H differs from C: C is about the PA's website/service being broken; H is about the PA's
official records *inside the IPA registry* (indicepa.gov.it) being wrong or stale — even if
the PA's own site works. One *segnalazione* per PA: a systemic problem across many entities
is still filed entity by entity to the DCD, never to the IPA Gestore (AgID-as-administrator
is not a tutela channel; CAD violations go only to the DCD).
G requires verifying absence on both dati.gov.it AND data.europa.eu before claiming total absence.
I differs from B and C: B is an automated-access barrier (CAPTCHA, login, broken API) that still
lets a human browser through; C is a malfunction. I is a *deliberate, working-as-designed*
restriction that blocks everyone — human and machine — based on the geographic origin of the IP.
Evidence of the block from a foreign IP (e.g. an HTTP 403 / connection reset reproducible from a
US exit, working from an Italian IP) is essential.

---

## Category A — Dati non in formato aperto / non machine-readable

**When:** Data exists and is published (website, interactive map, HTML table, PDF report)
but is not available in an open, machine-readable format (CSV, JSON, XML, etc.).

**Additional questions to ask the user:**
- Is the data available in any downloadable format? Which?
- Is the data behind a login wall (SPID, CIE, registration)?
- Is there an official catalog entry (e.g. on dati.gov.it)?

**Articles to cite:** D.Lgs. 36/2006 art. 6 co. 1, 4; LG-OD REQUISITO 2; CAD art. 50 co. 1;
Direttiva (UE) 2019/1024.

**Adaptable legal language (Italian):**

```
[ENTE] rende disponibili i dati relativi a [DESCRIZIONE] unicamente in formato
[HTML/PDF/mappa interattiva], privo di leggibilità meccanica. Tale modalità di pubblicazione
contrasta con:

- l'art. 6, comma 1, del D.Lgs. 36/2006, che impone la messa a disposizione dei documenti
  in formato aperto e leggibile meccanicamente;
- il comma 4 del medesimo articolo, che sancisce il principio dell'apertura fin dalla
  progettazione e per impostazione predefinita;
- il REQUISITO 2 delle Linee guida AgID in materia di apertura dei dati (LG-OD), che impone
  che i dati siano resi disponibili in formato aperto e leggibile meccanicamente ad almeno
  3 stelle (file strutturato in formato aperto, es. CSV, JSON, XML);
- l'art. 50, comma 1, del CAD, che richiede che i dati siano resi disponibili in modo da
  consentirne la fruizione e il riutilizzo.

La pubblicazione in formato [FORMATO ATTUALE] non consente l'estrazione e il riutilizzo
automatico dei dati, rendendo di fatto impossibile qualsiasi analisi, visualizzazione o
elaborazione sistematica.
```

**Remedy to request:** "pubblichi i dati relativi a [DATASET] in formato aperto e leggibile
meccanicamente (es. CSV, JSON), con metadati descrittivi e licenza aperta, e li cataloghi
nel catalogo nazionale dei dati aperti."

---

## Category B — Barriere tecniche all'accesso automatizzato

**When:** Data is nominally available but access is blocked by: mandatory CAPTCHA on
download, compulsory SPID/CIE authentication to access open data, non-functional APIs
(declared but returning errors), or unstable URLs not exposed in the catalog.

**Additional questions to ask the user:**
- What exactly blocks the download? (CAPTCHA / login / API error message?)
- Can you share the exact error message or URL?
- Are the API documented? Where?

**Articles to cite:** D.Lgs. 36/2006 art. 6 co. 1, 4, 5; LG-OD REQUISITO 1, 2;
Direttiva (UE) 2019/1024.

**Adaptable legal language (Italian):**

```
Il portale [URL] dichiara di rendere disponibili i dati in formato aperto, ma introduce
le seguenti barriere tecniche che rendono impossibile qualsiasi accesso automatizzato:

[DESCRIBE SPECIFIC BARRIER: CAPTCHA obbligatorio su ogni download / autenticazione SPID
obbligatoria / API che restituiscono sistematicamente errore [MESSAGGIO] / URL non
documentati e non esposti nel catalogo]

Ciò contrasta con:

- l'art. 6, comma 1, del D.Lgs. 36/2006, che impone la disponibilità dei dati in formato
  leggibile meccanicamente — standard che implica l'accessibilità senza barriere manuali;
- l'art. 6, comma 5, del medesimo decreto, che impone la disponibilità dei dati dinamici
  tramite "API adeguate" — che tali non sono se restituiscono errore o richiedono
  autenticazione per accedere a dati aperti;
- il REQUISITO 1 delle LG-OD, che impone la disponibilità dei dati "per il riutilizzo a
  fini commerciali e non commerciali" senza restrizioni indebite;
- la Direttiva (UE) 2019/1024, che afferma che le condizioni di accesso "non riducono
  indebitamente le possibilità di riutilizzo".
```

**Remedy to request:** "rimuova le barriere tecniche che impediscono l'accesso automatizzato
ai dati (es. elimini il CAPTCHA dai download / renda le API funzionanti e documentate /
pubblichi URL stabili nel catalogo) e garantisca l'accesso senza autenticazione ai dati
di natura aperta."

---

## Category C — Portale o servizio non funzionante / obsoleto

**When:** A PA's website or digital service is significantly degraded: persistent downtime,
broken search functions, missing HTTPS, severely outdated software, or features declared
available that are actually inaccessible.

**Additional questions to ask the user:**
- Which specific functions are broken? Since when?
- Is the issue documented anywhere (no notice on the site)?
- HTTP or HTTPS? What browser warning appears?

**Common weaknesses for this category:**
- Transient outage: if the issue was intermittent or already resolved at filing time, the DCD
  will likely archive under art. 5 lett. c Regolamento (carenza di elementi informativi). Collect dated evidence of
  persistence — screenshots with dates spanning several weeks, or a public status notice from
  the PA. Without this, the complaint is unlikely to proceed.

**Articles to cite:** CAD art. 7 co. 1 (qualità servizi online); Linee guida di design AgID
(TLS/HTTPS obbligatorio); CAD art. 17 co. 1-quater.

**Adaptable legal language (Italian):**

```
Il sito [URL], di competenza di [ENTE], presenta le seguenti criticità persistenti che
compromettono la consultabilità e l'usabilità del servizio:

[DESCRIBE: ricerca non funzionante / servizio non raggiungibile / assenza HTTPS /
sistema obsoleto senza aggiornamenti da anni]

In particolare:
- [CRITICITÀ 1 con evidenza tecnica e data di rilevazione]
- [CRITICITÀ 2 con evidenza tecnica e data di rilevazione]

Ciò contrasta con:

- l'art. 7 del CAD, che impone che i soggetti pubblici rendano disponibili on-line i propri
  servizi nel rispetto degli standard e dei livelli di qualità individuati da AgID;
[IF HTTP:] - le Linee guida AgID sulla sicurezza (TLS e cipher suite) e le Linee guida di
  design per i siti web della PA, che rendono obbligatorio l'uso del protocollo HTTPS;
- il principio di reperibilità e qualità dei servizi digitali.

L'impatto concreto è il seguente: [DESCRIBE IMPACT on citizens, professionals, businesses].
```

**Remedy to request:** "ripristini il corretto funzionamento del servizio [SPECIFICO] e
adegui il sito agli standard di sicurezza e qualità previsti dalle Linee guida AgID,
in particolare [HTTPS / ricerca funzionante / aggiornamento sistema]."

---

## Category D — Licenza inadeguata / violazione "open by default"

**When:** Data or content published by a PA carries: a restrictive copyright notice that
limits reuse; no license at all (different from the "open by default" presumption); a license
that explicitly prohibits commercial use or redistribution; or conditions contradicting D.Lgs.
36/2006.

**Additional questions to ask the user:**
- Where exactly are the restrictive clauses? (URL of the legal notice / license page)
- What does the clause say? (exact quote if possible)
- Is there a specific dataset or all content on the site?

**Articles to cite:** CAD art. 52 co. 2 (open by default); D.Lgs. 36/2006 art. 6 co. 4;
LG-OD REQUISITO 1.

**Adaptable legal language (Italian):**

```
Le note legali / la licenza pubblicata da [ENTE] alla pagina [URL] contengono le seguenti
disposizioni restrittive:

"[CITAZIONE ESATTA DELLA CLAUSOLA RESTRITTIVA]"

Tali condizioni contrastano con:

- l'art. 52, comma 2, del CAD, secondo cui i dati e i documenti pubblicati dalle
  pubbliche amministrazioni "senza l'espressa adozione di una licenza [...] si intendono
  rilasciati come dati di tipo aperto" — principio noto come "open by default";
- l'art. 6, comma 4, del D.Lgs. 36/2006, che sancisce il principio dell'apertura fin
  dalla progettazione e per impostazione predefinita;
- il REQUISITO 1 delle LG-OD, che impone la disponibilità dei dati per il riutilizzo
  "a fini commerciali e non commerciali".

Le restrizioni adottate non appaiono motivate da specifiche eccezioni previste dalla
normativa vigente, né è indicata alcuna giustificazione puntuale per l'adozione di
condizioni più restrittive rispetto allo standard "open by default".
```

**Remedy to request:** "adegui le note legali / la licenza pubblicata sul sito alla normativa
vigente in materia di open data, adottando una licenza aperta conforme (es. CC0, CC BY 4.0,
IODL 2.0) e rimuovendo le restrizioni non motivate al riutilizzo dei contenuti istituzionali."

---

## Category E — Silenzio su richiesta di riutilizzo (art. 5 D.Lgs. 36/2006)

**When:** The user sent a formal data-reuse request to a PA under art. 5 D.Lgs. 36/2006,
the 30-day deadline has expired (+ any communicated extension), and the PA has not responded,
not provided the data, and not issued a motivated refusal.

**Additional questions to ask the user:**
- Exact date the request was sent. Via PEC? Which address?
- Do you have the PEC delivery receipts (accettazione + consegna)?
- Did the PA acknowledge receipt or request an extension?
- Was a previous DCD complaint already filed about this?

**Common weaknesses for this category:**
- No PEC delivery receipts (ricevuta di accettazione + ricevuta di avvenuta consegna): without
  these the user cannot prove the request was sent; the DCD will archive under art. 5c
  Regolamento (carenza di elementi informativi). If receipts are unavailable, advise resending
  the request via PEC and waiting out the 30-day deadline before filing.
- Request sent via ordinary email, not PEC: produces no legal delivery proof; same consequence.
- Generic or massive request: categories of documents with no number, no time frame, or a
  large volume of data. Case law treats these as grounds for a legitimate refusal (Cons.
  Stato, Ad. Plen., n. 10/2020: "richieste manifestamente onerose o sproporzionate",
  "richieste massive uniche [...] o richieste massive plurime"; Sez. IV, n. 9470/2024, where
  a request for whole categories of documents with no time frame was held an abuse of
  right). These rulings concern documentary access and FOIA; Sez. IV n. 9470/2024 frames
  abuse as a general limit on every kind of access, so expect a PA to raise it against a
  reuse request too, although no ruling applying these categories to reuse has been found
  (searched December 2026). For reuse, the request is judged on its original wording: TAR
  Lazio, Sez. I, n. 23877/2025 disregarded clarifications made only in court and held the
  request's "opacità esplicativa" against the requester. Remedy: if the prior request was
  generic or unclear, advise a new, narrow one (named dataset, period, format) before filing.
- Request for data the PA would have to build: art. 6 co. 2 D.Lgs. 36/2006 exempts the PA
  from creating or adapting documents and from extracts that take more than simple handling.
  If the data do not exist as a file, the silence is weaker ground; consider a FOIA instead
  (see *Reuse request or FOIA* in SKILL.md).
- Same request sent to many PAs at once: Cons. Stato, Sez. III, n. 7973/2025 upheld refusals
  of an identical request sent "a tappeto" to many laboratories, combined with heavy data
  processing and a private interest. One complaint per PA is still right for the DCD, but
  the facts section should show that the request to *this* PA was specific and proportionate,
  and state its public-interest purpose. Requests from several associations working together
  can count as one "centro di interessi" (Ad. Plen. n. 10/2020).
- Large digital requests: digital form does not make volume light. Cons. Stato, Sez. VI, n.
  9389/2024 upheld the refusal of some 15,000 documents with attachments ("il fatto che siano
  documenti digitali non rende sostanzialmente più facile la gestione"), yet ordered access to
  the narrow part (the 39 funded projects), because the PA could have granted it in part. A
  request that names a small, defined set is harder to refuse; see the *Richiesta determinata
  e non onerosa* paragraph in SKILL.md.

**Articles to cite:** D.Lgs. 36/2006 art. 5 co. 1, 3; CAD art. 17 co. 1-quater.

**Adaptable legal language (Italian):**

```
In data [DATA], il/la segnalante ha presentato formale richiesta di riutilizzo dei dati
ai sensi dell'art. 5 del D.Lgs. 36/2006 all'indirizzo [PEC/EMAIL DI DESTINAZIONE], chiedendo
[OGGETTO DELLA RICHIESTA].

Decorso il termine di trenta giorni previsto dall'art. 5, comma 1, del D.Lgs. 36/2006
(scadenza: [DATA SCADENZA]), [ENTE] non ha:
- reso disponibili i dati richiesti;
- comunicato alcuna proroga entro i ventuno giorni previsti dal medesimo articolo;
- adottato un provvedimento espresso di diniego motivato ai sensi del comma 3.

Si configura pertanto un silenzio-inadempimento in violazione dell'art. 5, comma 1, del
D.Lgs. 36/2006, nonché la mancata adozione del provvedimento motivato prescritto dal
comma 3 in caso di diniego.

[IF APPLICABLE: Si segnala inoltre che analogo comportamento era già stato portato
all'attenzione del Difensore Civico per il Digitale in data [DATA PRECEDENTE SEGNALAZIONE],
protocollo [N.], senza che [ENTE] abbia posto rimedio alla situazione.]
```

**Remedy to request:** "solleciti [ENTE] a concludere il procedimento avviato con la richiesta
del [DATA], rendendo disponibili i dati richiesti in formato aperto con licenza aperta,
ovvero adottando un provvedimento espresso e motivato di diniego con indicazione dei mezzi
di tutela, ai sensi dell'art. 5, commi 1 e 3, del D.Lgs. 36/2006."

### Variant — motivated refusal

**When:** The PA answered the reuse request with an express denial, typically citing the
burden of the request, its massive character, or the need to create or adapt documents
(art. 6 co. 2 D.Lgs. 36/2006).

**Tell the user first — remedies differ from the silence case:**
- Against an express denial, the remedies are those of art. 25 co. 4-5 L. 241/1990, as
  referred to by art. 5 co. 5 D.Lgs. 36/2006: appeal to the TAR, or a request for review to
  the territorial difensore civico (regional and local entities) or to the Commissione per
  l'accesso (State administrations), within 30 days. The denial must state these remedies.
- Against *silence*, by contrast, the remedy is the TAR action against inaction (art. 117
  c.p.a.), not the Commissione per l'accesso: Cons. Stato, Sez. III, n. 2818/2025, as applied by the
  Commissione per l'accesso in decision n. 3110 of 31 March 2026, which declared itself not
  competent on a silence case.
- A DCD complaint can run alongside, but it does not annul the denial. It fits when the
  refusal also exposes a digitalization breach — for example, data the PA should already
  publish in open format (Categories A, D, G) — and should be framed on that breach.

**Assess the refusal before drafting:**
- Burdensomeness must be shown on objective grounds (Ad. Plen. n. 10/2020: "da valutarsi
  ovviamente in base a parametri oggettivi"). In Sez. III n. 7973/2025 the refusal held
  because a court-ordered inquiry showed the data needed processing, summarizing,
  anonymizing and organizing. A refusal that only repeats a formula ("richiesta onerosa",
  "massiva") without saying what work is needed is open to challenge.
- Did the PA try to narrow the request with the requester before refusing? For FOIA, TAR
  Campania, Sez. VI, n. 2486/2019 annulled a "massive request" refusal that showed no volume
  of documents and skipped the "dialogo cooperativo" recommended by Circolare Funzione
  Pubblica n. 2/2017. That ruling concerns FOIA, not reuse, so cite it as an argument by
  analogy, not as binding on reuse.
- "We would have to create the document" holds under art. 6 co. 2 D.Lgs. 36/2006 only if the
  data really do not exist as a file or export. If the PA already publishes or holds them in
  a dataset, a database export or a periodic report, say so with evidence.

**Adaptable legal language (Italian):**

```
In data [DATA], il/la segnalante ha presentato formale richiesta di riutilizzo dei dati
ai sensi dell'art. 5 del D.Lgs. 36/2006, chiedendo [OGGETTO, PERIODO, FORMATO].

Con nota del [DATA], [ENTE] ha negato il riutilizzo motivando [SINTESI DELLA MOTIVAZIONE].

Tale motivazione non appare sufficiente, in quanto [SCEGLIERE:
- non indica in base a quali elementi oggettivi la richiesta comporterebbe un carico di
  lavoro sproporzionato, limitandosi a una formula generica;
- i dati richiesti risultano già detenuti da [ENTE] in forma strutturata, come dimostra
  [EVIDENZA: dataset, esportazione, report, pubblicazione], e non richiedono la creazione
  di nuovi documenti ai sensi dell'art. 6, comma 2, del D.Lgs. 36/2006].

[IF APPLICABLE: Si evidenzia inoltre che i dati in questione rientrano tra quelli che
[ENTE] è tenuto a rendere disponibili in formato aperto ai sensi di [NORMA], circostanza
che configura una violazione autonoma della disciplina sulla digitalizzazione.]
```

**Remedy to request:** "inviti [ENTE] a riesaminare la richiesta del [DATA] e a rendere
disponibili i dati in formato aperto, ovvero a motivare il diniego con elementi oggettivi
ai sensi dell'art. 5, comma 3, e dell'art. 6, comma 2, del D.Lgs. 36/2006."

---

## Category F — Sollecito: mancata azione su precedente segnalazione al DCD

**When:** The user has already filed a DCD complaint (Funzione A) and either: the DCD did
not respond within 90 days, or the DCD transmitted the complaint to AGID but the PA has
not remedied the violation.

**Additional questions to ask the user:**
- Date of the previous segnalazione. Protocol number assigned by AGID?
- Did you receive any response from the DCD?
- Is the PA's conduct still the same as described in the original complaint?

**Common weaknesses for this category:**
- No protocol number: without it the DCD cannot link the two complaints and may treat the
  follow-up as a fresh case. If the number is unavailable, use the submission date and PEC
  delivery receipt as identifiers; note the gap explicitly in the complaint.
- 90-day clock not yet expired: verify that 90 calendar days have passed, accounting for the
  legal suspensions (10–20 agosto, 25 dicembre–1 gennaio, plus up to 20 days for internal
  AgID consultation). Filing too early weakens the urgency argument.

**Articles to cite:** CAD art. 17 co. 1-quater; Regolamento DCD art. 8; CAD art. 18-bis.

**Adaptable legal language (Italian):**

```
In data [DATA PRIMA SEGNALAZIONE], il/la segnalante aveva già presentato a codesto Ufficio
segnalazione relativa alle medesime violazioni da parte di [ENTE], regolarmente protocollata
con n. [NUMERO DI PROTOCOLLO / "e ricevuta di protocollo"].

A distanza di [N MESI] dalla prima segnalazione, [ENTE] non ha posto alcun rimedio alla
violazione originariamente segnalata. [DESCRIVI LA SITUAZIONE ATTUALE: i dati continuano ad
essere pubblicati con le medesime criticità / il portale è ancora non funzionante / ecc.]

[IF DCD DID NOT RESPOND:] Inoltre, codesto Ufficio non ha comunicato al segnalante l'avvio
del procedimento né l'eventuale archiviazione della prima segnalazione, ai sensi dell'art. 8
del Regolamento (D.T. n. 270/2022).

Con la presente si sollecita pertanto un intervento più incisivo ai sensi dell'art. 18-bis
del CAD, inclusa l'eventuale applicazione delle sanzioni ivi previste in caso di persistente
inadempienza da parte di [ENTE].
```

**Remedy to request:** "accerti lo stato della precedente segnalazione (prot. [N.]) e, ove
[ENTE] non abbia ancora ottemperato, eserciti i poteri di cui all'art. 18-bis del CAD,
compresi, se del caso, i poteri sanzionatori ivi previsti."

---

## Category G — Mancata pubblicazione di dataset ad alto valore (HVD)

**When:** A PA responsible for one or more High Value Dataset (HVD) categories defined in
Reg. (UE) 2023/138 has not published the required datasets — i.e., the datasets are entirely
absent from the national open data catalog (dati.gov.it) and not accessible via API, past
the 9 June 2024 deadline.

Distinct from Category A (wrong format) and Category B (access barriers): here the data
does not exist at all in the catalog.

**Additional questions to ask the user:**
- Which HVD category is affected? (geospaziale / osservazione della terra e ambiente /
  meteorologica / statistica / imprese e proprietà societaria / mobilità)
- Which specific PA is responsible? Note: multiple PAs may hold obligations per category.
  For "imprese": Camere di Commercio / Unioncamere; for "mobilità": MIT + Regioni.
  Draft one *segnalazione* per PA.
- Have you verified on dati.gov.it filtering by the `hvd_category` field? What result?
- Have you cross-checked on data.europa.eu for Italian datasets in this category?

**Common weaknesses for this category:**
- Not verified on data.europa.eu: if the dataset exists on the EU portal but not on dati.gov.it,
  the violation is cataloging failure (weaker, closer to Category A) rather than total absence.
  Always verify on both portals and document the search results in the complaint.
- PA outside the HVD obligation scope: verify the PA is an "ente pubblico" under D.Lgs. 36/2006
  art. 1 co. 2 and actually holds datasets in the claimed HVD category. Publicly owned but
  private-law entities may not be obligated. If scope is uncertain, note it in the complaint.

**Articles to cite:** Reg. (UE) 2023/138 artt. 3 par. 1 e 4 parr. 2–3; D.Lgs. 36/2006 artt.
12-bis co. 1, 9 co. 2 e 12 ult. co.

**Adaptable legal language (Italian):**

```
[ENTE] non ha reso disponibile alcuna serie di dati rientrante nella categoria
"[CATEGORIA HVD]" prevista dall'allegato del Regolamento di esecuzione (UE) 2023/138 della
Commissione, del 21 dicembre 2022, né sul catalogo nazionale dei dati aperti (dati.gov.it)
né tramite API accessibili pubblicamente.

Tale inadempienza perdura da oltre [N MESI] rispetto alla scadenza del 9 giugno 2024, data
dalla quale il Regolamento è applicabile ai sensi del suo articolo 6 (pubblicato in GUUE
L 19/43 del 20 gennaio 2023, entrato in vigore il 9 febbraio 2023, applicabile dal 9 giugno
2024). L'assenza è stata verificata direttamente su dati.gov.it tramite filtro sul campo
hvd_category e confermata su data.europa.eu.

Ciò contrasta con:

- l'art. 3, paragrafo 1, del Reg. (UE) 2023/138, che impone agli enti pubblici che
  detengono serie di dati di elevato valore di garantirne la messa a disposizione "in
  formati leggibili meccanicamente tramite API corrispondenti alle ragionevoli esigenze dei
  riutilizzatori";
- l'art. 4, paragrafo 2, del medesimo Regolamento, che estende l'obbligo alle serie di
  dati esistenti create prima della data di applicazione;
- l'art. 4, paragrafo 3, del medesimo Regolamento, che impone licenza CC0 o CC BY 4.0;
- l'art. 12-bis, comma 1, del D.Lgs. 24 gennaio 2006, n. 36, che recepisce
  nell'ordinamento nazionale tali obblighi, disponendo che le serie di dati di elevato
  valore siano rese disponibili gratuitamente, leggibili meccanicamente, fornite mediante
  API e come download in blocco;
- l'art. 9, comma 2, del medesimo D.Lgs. 36/2006, che impone l'utilizzo del catalogo
  nazionale dei dati aperti gestito da AgID (dati.gov.it) come "punto di accesso unico alle
  serie di dati";
- l'art. 12, ultimo comma, del D.Lgs. 36/2006, che prevede esplicitamente il ricorso
  al difensore civico per il digitale in caso di violazione delle disposizioni del decreto.

Il Regolamento (UE) 2023/138 è direttamente applicabile negli Stati membri ai sensi
dell'art. 288, secondo comma, del TFUE, senza necessità di recepimento nazionale.
[ENTE] rientra nell'ambito soggettivo di applicazione ai sensi [dell'art. 1, comma 2, del
D.Lgs. 36/2006 / dell'art. 2, comma 2, del CAD — eliminare la variante non applicabile].
```

**Remedy to request:** "pubblichi le serie di dati ad alto valore della categoria
"[CATEGORIA HVD]" in formati leggibili meccanicamente tramite API pubblica con licenza CC0
o CC BY 4.0, le renda disponibili come download in blocco ove applicabile, e le cataloghi
su dati.gov.it con il campo hvd_category valorizzato, nel rispetto del Reg. (UE) 2023/138
e dell'art. 12-bis del D.Lgs. 36/2006."

---

## Category H — Dati nell'IPA non aggiornati, incompleti o errati

**When:** A PA's records in the IPA — Indice dei domicili digitali delle pubbliche
amministrazioni e dei gestori di pubblici servizi (indicepa.gov.it) — are wrong, incomplete,
or stale: missing or invalid PEC/email, a non-PEC address where a domicilio digitale is
required, a web domain that no longer resolves, or a "data di ultima verifica" older than six
months. The CAD obliges every entity to keep its IPA data current and to verify it at least
every six months; failing to do so is a CAD violation reportable to the DCD.

This is distinct from Category C: C concerns the PA's own website/service being degraded; H
concerns the official records the PA is legally required to maintain *inside the IPA*, even if
its website works fine.

**Additional questions to ask the user:**
- Which entity? Capture its **Codice IPA** (unique identifier) and the URL of its IPA public
  page (the entity detail page on https://www.indicepa.gov.it/).
- Which datum is wrong or missing? (PEC del protocollo / domicilio digitale di una AOO /
  email / dominio web non risolvente / altro). Be specific.
- What is the **data di ultima verifica** shown on the IPA public page? Is it older than 6
  months?
- How was the error observed? (es. PEC che rimbalza, dominio che non risolve, contatto
  inesistente). A dated, reproducible observation is essential.

**Common weaknesses for this category:**
- No specific datum identified: the DCD cannot invite the PA to fix "the IPA in general".
  Pin down the exact field, the exact wrong value, and the correct expected behavior.
- No evidence the datum is actually wrong: a PEC that bounces, a `dig`/`nslookup` showing an
  NXDOMAIN, a screenshot of the IPA page with the stale verification date. Without dated proof
  the complaint risks archiviazione under art. 5 lett. c Regolamento (carenza di elementi).
- Confusing the channel: the fix is requested from the DCD, which then invites the PA (the
  data owner) to correct its own record. Do not address AgID-as-Gestore IPA: it administers
  the registry but is not a tutela channel, and the responsibility for the data lies with each
  entity (art. 6-ter co. 3 CAD).
- Systemic phenomenon: if many entities are affected, this is still filed one *segnalazione*
  per PA. Note the systemic context if useful, but the complaint must target one identified
  entity with one identified error.

**Articles to cite:** CAD art. 6-ter co. 3 (obbligo di aggiornamento e verifica almeno
semestrale dei dati in IPA); CAD art. 47 co. 3 (PEC del protocollo da pubblicare in IPA per
ciascuna AOO) ove rilevi una PEC errata/mancante; CAD art. 6-quinquies (IPA consultabile in
formato aperto) ove rilevi sul dato pubblico; CAD art. 17 co. 1-quater.

**Adaptable legal language (Italian):**

```
I dati di [ENTE] (Codice IPA: [CODICE]) pubblicati nell'Indice dei domicili digitali delle
pubbliche amministrazioni e dei gestori di pubblici servizi (IPA) risultano [errati /
incompleti / non aggiornati] nei seguenti termini:

[DESCRIVERE il dato specifico: es. la PEC associata all'AOO [NOME] / il domicilio digitale /
l'indirizzo email / il dominio web — con il valore attualmente presente in IPA]

In particolare:
- [CRITICITÀ 1 con evidenza e data di rilevazione: es. la PEC [indirizzo] restituisce errore
  di mancata consegna in data [data]]
- [CRITICITÀ 2: es. il dominio [dominio] non risolve (NXDOMAIN) alla data [data]]
- [se applicabile] la "data di ultima verifica" riportata nella scheda pubblica dell'Ente è
  [data], anteriore di oltre sei mesi rispetto alla data odierna.

Ciò contrasta con:

- l'art. 6-ter, comma 3, del CAD, che impone a ciascun soggetto iscritto di aggiornare
  tempestivamente i propri dati nell'IPA e di verificarli almeno ogni sei mesi secondo le
  indicazioni di AgID;
[SE PEC ERRATA/MANCANTE:] - l'art. 47, comma 3, del CAD, che impone alle pubbliche
  amministrazioni di pubblicare nell'IPA gli indirizzi di posta elettronica certificata a cui
  inviare le comunicazioni e le istanze, per ciascun registro di protocollo;
[SE RILEVA SUL DATO PUBBLICO:] - l'art. 6-quinquies del CAD, che configura l'IPA come elenco
  pubblico consultabile da chiunque e realizzato in formato aperto, presupponendo dati
  corretti e fruibili.

L'impatto concreto è il seguente: [DESCRIVERE: impossibilità per cittadini, professionisti o
altre PA di inviare comunicazioni valide a tutti gli effetti di legge al domicilio digitale
dell'Ente, con pregiudizio per [istanze / notifiche / fatturazione elettronica / ...]].
```

**Remedy to request:** "inviti [ENTE] ad aggiornare e correggere senza ritardo i dati
pubblicati nell'IPA — in particolare [DATO SPECIFICO] — e a procedere alla verifica periodica
almeno semestrale prevista dall'art. 6-ter, comma 3, del CAD."

---

## Category I — Blocco geografico dell'accesso (geo-blocking)

**When:** A PA's website or digital service is deliberately unreachable from outside Italy (or
from specific countries) because of IP-geolocation filtering — typically a WAF/CDN geo-fence
adopted "per motivi di sicurezza". The site works from an Italian IP but returns an error
(HTTP 403, connection reset, timeout) from a foreign one. This blocks Italian citizens abroad
(AIRE), foreign researchers/journalists, and any automated cross-border reuse.

**Framing — do not overclaim.** No norm *authorises* geo-blocking, and none *explicitly*
prohibits it. The correct argument is that a blanket geographic block is a **restriction of an
access right** whose **necessity and proportionality the PA must justify** — and an
indiscriminate block of everyone abroad does not pass that test. Concede that targeted,
proportionate security measures (WAF rules, rate limiting, bot mitigation) are legitimate; the
violation is the *disproportion* of excluding all legitimate foreign access to mitigate a
subset of threats.

**Additional questions to ask the user:**
- From which country/IP was the block observed, and what exactly happened? (error code, message)
- Is the same URL reachable from an Italian IP? (the contrast is the core evidence)
- Date(s) of observation. Is it persistent or intermittent?
- What does the block affect — the whole site, the open-data/trasparenza section, an API?
- Did the PA state anywhere that access is restricted "for security reasons"?

**Common weaknesses for this category:**
- No reproducible evidence from a foreign IP: a single screenshot is weak. Collect dated proof
  of the block from a US/EU exit AND of the page working from an Italian IP (curl headers, HTTP
  status, traceroute/timestamp). Without the contrast the DCD cannot identify the problem.
- Intermittent/transient block: if it was a temporary mitigation already lifted, the DCD will
  archive under art. 5 lett. c Regolamento. Document persistence over time.
- Do NOT cite Reg. (UE) 2018/302 (the "geoblocking" regulation): it applies to traders /
  e-commerce, not PAs — an opponent will use it to discredit the complaint.
- The strongest single provision (art. 2, co. 2, D.Lgs. 33/2013 — access to sites "direttamente
  ed immediatamente, senza autenticazione ed identificazione") sits in the *trasparenza* domain,
  at the edge of the DCD perimeter (closer to ANAC/RPCT). Cite it as supporting principle, not
  as the backbone of a DCD complaint; lead with the CAD and D.Lgs. 36/2006 grounds below.

**Articles to cite:** CAD art. 53 (reperibilità/usabilità dei siti); CAD art. 9 (partecipazione
dei cittadini anche residenti all'estero); CAD art. 7 co. 1 (qualità dei servizi on-line); CAD
art. 50 co. 1 (disponibilità e fruibilità dei dati); D.Lgs. 36/2006 art. 8 co. 2 e 4 (condizioni
proporzionate e non discriminatorie, divieto di discriminazione anche transfrontaliera); CAD
art. 17 co. 1-quater. Supporting: D.Lgs. 33/2013 art. 2 co. 2 (vedi avvertenza sopra).

**Adaptable legal language (Italian):**

```
Il sito [URL], di competenza di [ENTE], non è raggiungibile dall'estero a causa di un filtro
basato sulla geolocalizzazione dell'indirizzo IP. In particolare, in data [DATA] la pagina
[URL] ha restituito [HTTP 403 / connessione azzerata / timeout] se richiesta da un indirizzo IP
[statunitense/estero], mentre risultava regolarmente accessibile dallo stesso momento da un
indirizzo IP italiano. Il blocco appare adottato "per motivi di sicurezza".

Tale misura, nella sua attuale configurazione generalizzata, esclude dall'accesso i cittadini
italiani residenti all'estero, i riutilizzatori e i ricercatori esteri, nonché qualsiasi
accesso transfrontaliero ai dati e ai servizi dell'Ente. Ciò contrasta con:

- l'art. 53 del CAD, che impone che i siti istituzionali rispettino i principi di reperibilità,
  elevata usabilità e semplicità di consultazione, qui compromessi dall'impossibilità di
  raggiungere il sito da determinati Paesi;
- l'art. 9 del CAD, che riconosce e promuove la partecipazione dei cittadini "anche residenti
  all'estero" all'uso dei servizi digitali della pubblica amministrazione;
- l'art. 7, comma 1, del CAD, che impone la disponibilità on-line dei servizi nel rispetto dei
  livelli di qualità individuati da AgID;
- l'art. 50, comma 1, del CAD, che impone che i dati siano resi disponibili e fruibili;
- l'art. 8, commi 2 e 4, del D.Lgs. 36/2006, secondo cui il riutilizzo può essere soggetto solo
  a condizioni "obiettive, proporzionate, non discriminatorie e giustificate da un pubblico
  interesse" e le condizioni non possono comportare discriminazioni "compreso il riutilizzo
  transfrontaliero".

Non si contesta la legittimità di misure di sicurezza mirate e proporzionate (es. regole WAF,
limitazione del traffico, mitigazione dei bot); si contesta la sproporzione di un blocco
geografico generalizzato, che sacrifica ogni accesso legittimo dall'estero per fronteggiare un
sottoinsieme di minacce, in assenza di una giustificazione puntuale di necessità e
proporzionalità il cui onere ricade sull'Ente.

[FACOLTATIVO, come principio di supporto:] Si richiama altresì l'art. 2, comma 2, del D.Lgs.
33/2013, secondo cui alla pubblicazione corrisponde "il diritto di chiunque di accedere ai siti
direttamente ed immediatamente, senza autenticazione ed identificazione".
```

**Remedy to request:** "rimuova il blocco geografico generalizzato dell'accesso al sito [URL],
sostituendolo, ove necessario, con misure di sicurezza mirate e proporzionate che non
precludano l'accesso legittimo dall'estero ai dati e ai servizi dell'Ente, e garantisca la
raggiungibilità del sito indipendentemente dalla provenienza geografica dell'indirizzo IP."
