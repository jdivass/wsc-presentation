# WSC 2026 presentation

English Reveal.js presentation for Universidad del Valle de Guatemala (WSC Simulation Challenge 2026). It preserves the maritime ocean-blue, Shoegaze violet and crimson palette, typography, translucent cards, shipping illustrations, 2D speaker vertical stacks, and animations.

The **29 main slides** follow the five speakers in order, with every spoken paragraph included once and in order in the speaker notes. The session format is **15:00 presentation + 5:00 Q&A** (`20:00` total): Omar 2:30, Andrés 2:15, Julián 4:30, Alejandro 2:15 and Marcelo 3:30. Slides advance manually.

Every main slide contains a data-backed or explicitly labelled schematic/illustrative SVG figure with explicit physical or dimensionless units (`CRL (days)`, `ATT (days)`, `TEU`, `hours`, `nm`, `knots`, `simulation days`, `route cycles`, `×`).

The **13 backup slides** cover the simulator rules and callbacks, base network distances and nominal cycles, official Round 2 events, delivered routing and spacing parameters, benchmark scenarios, ablations and rejected trials, complete CRL/ATT/TEU results, Round 3 development commit history, and official delivery packaging. A linked index follows the closing slide.

## Storyline and rehearsal schedule

| Speaker | Slides | Focus | Starts | Planned duration |
| --- | --- | --- | --- | --- |
| Omar | 1–4 | Challenge, four observations, CRL metric | 0:00 | 2:30 |
| Andrés | 5–8 | Round 2 starting point, principles, architecture, v1–v3 | 2:30 | 2:15 |
| Julián | 9–16 | Understand → predict → route cargo → manage vessels | 4:45 | 4:30 |
| Alejandro | 17–20 | Test bench, robust score, rejected ideas, v3 synergy | 9:15 | 2:15 |
| Marcelo | 21–29 | Sets A/B/C results, lessons, limitations, next steps, closing | 11:30 | 3:30 |
| Q&A | 30–42 | Questions & technical backup slides | 15:00 | 5:00 |

Speaker notes retain every spoken paragraph and handoff from the revised script. Each notes panel identifies its speaker's planned start and total slot. Timing is a rehearsal guide; slides advance manually.

Participant names appear in the private speaker notes and rehearsal documents. Audience slides show the topic or strategy stage, with a numbered storyline on the opening slide.

### Slides for each participant

The numbers below match the deck's slide counter. Links open the corresponding slide while `make serve` is running. This list is generated from `content/deck.json`.

<!-- speaker-slides:start -->

| Slide | Participant | Title |
| --- | --- | --- |
| 1 | Omar | [The Blind Round](http://localhost:8000/#/welcome) |
| 2 | Omar | [Four controllable decisions in a discrete-event simulator](http://localhost:8000/#/challenge) |
| 3 | Omar | [Four network characteristics shaped our design](http://localhost:8000/#/observations) |
| 4 | Omar | [Minimize Cumulative Resilience Loss (CRL)](http://localhost:8000/#/loss) |
| 5 | Andrés | [The Round 2 tailored strategy only recognized one scenario](http://localhost:8000/#/starting-point) |
| 6 | Andrés | [Three design principles for an unknown network](http://localhost:8000/#/principles) |
| 7 | Andrés | [Shared network state and independent fallback switches](http://localhost:8000/#/architecture) |
| 8 | Andrés | [Three internal development versions for Round 3](http://localhost:8000/#/versions) |
| 9 | Julián | [Partial berth closures versus full port closures](http://localhost:8000/#/understanding) |
| 10 | Julián | [Proactive service detours around slowed sailing legs](http://localhost:8000/#/detours) |
| 11 | Julián | [Live vessel prediction with an accuracy safeguard](http://localhost:8000/#/prediction) |
| 12 | Julián | [Earliest-arrival cargo routing across services](http://localhost:8000/#/routing) |
| 13 | Julián | [Arrival-time hysteresis for cargo replanning](http://localhost:8000/#/replanning) |
| 14 | Julián | [Composite priority score for berth allocation](http://localhost:8000/#/berths) |
| 15 | Julián | [Temporal headway adjustments for vessel spacing](http://localhost:8000/#/spacing) |
| 16 | Julián | [Post-disruption recovery via light-vessel spacing](http://localhost:8000/#/recovery) |
| 17 | Alejandro | [Ten-scenario benchmark over 500 simulation days](http://localhost:8000/#/bench) |
| 18 | Alejandro | [Internal robust score and validation workflow](http://localhost:8000/#/method) |
| 19 | Alejandro | [Single-scenario gains can hide losses elsewhere](http://localhost:8000/#/experiments) |
| 20 | Alejandro | [Combined recovery mechanisms drive the v3 breakthrough](http://localhost:8000/#/accepted) |
| 21 | Marcelo | [Reference scenario: progressive CRL reduction](http://localhost:8000/#/reference-results) |
| 22 | Marcelo | [CRL reductions hold across contrasting disruptions](http://localhost:8000/#/scenario-results) |
| 23 | Marcelo | [Set A · All 15 scenario–seed combinations (v2 vs v3)](http://localhost:8000/#/summary) |
| 24 | Marcelo | [Set B · 11 common combinations across v1, v2 and v3](http://localhost:8000/#/common-results) |
| 25 | Marcelo | [Set C · Robust score on the seven-scenario team bench](http://localhost:8000/#/robust-results) |
| 26 | Marcelo | [Three takeaways supported by the benchmark](http://localhost:8000/#/lessons) |
| 27 | Marcelo | [Evidence boundaries and remaining recovery cost](http://localhost:8000/#/limitations) |
| 28 | Marcelo | [Three proposed experiments for future validation](http://localhost:8000/#/next-steps) |
| 29 | Marcelo | [Simulate to sail better](http://localhost:8000/#/closing) |

<!-- speaker-slides:end -->

Slides **30–42** are shared technical backup for the **5:00 Q&A** window following the **15:00** presentation.

### Separate speaking scripts

- [Main presentation script](docs/presentation-script.txt): slides 1–29, organized by participant and slide, with planned start times, speaking slots and handoffs, incorporating audited units and definitions for TEU, ATT (`days`), CRL (`days`), official rounds (`Round 1`, `Round 2`, `Round 3`) vs. internal Round 3 development versions (`v1`, `v2`, `v3`), internal robust score `R (days)`, and experimental Sets A (15), B (11) and C (7).
- [Technical backup script](docs/technical-backup-script.txt): slides 30–42, with a question prompt and unit-audited explanatory speaking text for each slide. Use the relevant section during Q&A; it has no fixed speaker order or duration.

Both documents include slide links and report page references. Official competition rounds were **Round 1**, **Round 2** (tailored strategy reaching `−4.43 days` CRL on the known 5-event schedule) and **Round 3** (blind evaluation on an unseen scenario). Within our Round 3 work, **v1**, **v2** and **v3** are internal iterations of the general strategy, and **v3** is our final Round 3 submission (`entrega-ronda3`, PR #4).

The main script is calibrated for **15:00 of spoken presentation** (1,890 spoken words, ~126 words per minute across all five speakers: 120–132 wpm each) followed by **5:00 of Q&A**. All 15 benchmark rows in `content/results.json` were verified against `Tanktorm/Winter2Sim` (`resultados_nube/reporte.txt`, `resultados_nube/results.csv`, `AFINAR_R3.md`, `r3_bench.py`, and `response_strategies/r3_strategy.py` on branch `claude/kind-cori-b7g371`).

## Run

Python 3 is sufficient; the build has no third-party dependencies.

```sh
python3 scripts/build.py
python3 -m http.server 8000
```

Open <http://localhost:8000/>. The build generates `index.html` so the server root opens the presentation. The existing `presentation_blind_round_EN.html` URL also works.

- **Left / Right**: move between speaker sections (Omar, Andrés, Julián, Alejandro, Marcelo and Technical backup).
- **Down / Up**: move within the current section's slides.
- **Space**: advance sequentially through the deck.
- **S**: speaker view with the script, slide previews and timer; allow its popup.
- **F**: fullscreen.
- **Esc**: overview.
- **B**: pause / blackout.
- Use the closing slide's link to open the backup index, or visit `#/backup-index`.

Reveal.js 5.2.1 and its notes plugin load from jsDelivr. Google Fonts supplies Space Grotesk and Inter, with system font fallbacks. An internet connection is required for Reveal.js; the logo and custom code are local. Speaker view requires serving the deck over HTTP. See the official [Reveal configuration](https://revealjs.com/config/) and [speaker view documentation](https://revealjs.com/speaker-view/).

For PDF export, open `presentation_blind_round_EN.html?print-pdf` and print to PDF with background graphics enabled. The backup slides are included. The theme makes content visible without relying on entrance animations.

## Edit and build

```text
content/
  deck.json              Slide order, speaker, script paragraph IDs, report pages
  script.json            Authoritative November 29 script text and provenance
  backup-script.json     Technical Q&A prompts and speaking text for all backup slides
  results.json           Report Table 9 rows and Table 10 summaries
  experiments.json       Report Table 8 experiment outcomes
  slides/                One HTML fragment per main slide
  appendix/              One HTML fragment per technical backup slide
templates/
  presentation.html      HTML shell, shared ship symbols, dependency references
assets/
  css/presentation.css   Original ocean theme and technical backup layouts
  css/story.css          Layout for the explanatory main slides
  js/presentation.js    Reveal initialization and decorative background motion
  images/uvg-logo.jpg    Local university logo
scripts/
  build.py              Deterministic assembly and source validation
  speaker_scripts.py    Rehearsal document and README slide-list generation
  visuals/              SVG primitives and figures grouped by speaker/topic
  preview_visuals.py    Export standalone artwork previews
docs/
  presentation-script.txt      Generated main speaking script, by participant and slide
  technical-backup-script.txt  Generated technical speaking script, by backup slide
index.html                       Generated deck served at the site root
presentation_blind_round_EN.html  Identical generated deck at the original URL
```

Edit the source fragments, manifest or data, then run `make build`. Do not edit the generated deck or the two generated speaking documents directly. Main notes are attached by paragraph ID in `content/script.json`; technical notes come from `content/backup-script.json`. The build also refreshes the README's detailed participant slide list. Technical report page references are retained in the private speaker notes. Chart values and complete result tables are generated from `content/results.json`.

Route diagrams and fleet drawings are schematic. The booking and berth examples use illustrative values, explicitly labelled below the figures. The recovery diagram distinguishes the reported departure pattern from a schematic spacing response. The backup network table supplies complete service loops.

The 15-run comparison, 11-run comparison and seven-case robust score now have separate slides, as do limitations and proposed next steps. Their spoken paragraphs and sequence are unchanged.

## Sources and comparison sets

- User-provided “Simulation Challenge 2026: Presentation Script,” November 29, 2026, by Julián: authoritative speaking order, wording and section durations. This supersedes the older greeting in `WSC Script.docx`.
- `Informe_Tecnico_Ronda_Final_WSC2026f.pdf`, dated November 14, 2026: technical details and reported results. Page numbers refer to the PDF's printed pages.
- The original `presentation_blind_round_EN.html`: visual design and shipping artwork.

The original Word document and technical report are in the parent workspace. The updated speaking text and presentation data are committed here, so building does not require the original files.

The report's three comparison sets remain distinct: all 15 combinations, the 11 combinations common to all three versions, and the seven team scenarios at seed 2026. Summary scores reproduce report Table 10. Recomputing a robust score from the rounded Table 9 values can differ by 0.01 from the reported score.

## Validation

```sh
python3 scripts/build.py --check
node --check assets/js/presentation.js
```

The build checks script coverage and order, paragraph ownership, one uninterrupted block per speaker, planned start times, a 15-minute presentation total (+ 5 minutes Q&A), backup slides after the main talk, unique slide IDs, result rows, local assets, backup links and generated-file freshness. Freshness includes both speaking documents and the README participant slide list. Every backup slide must have a question prompt and technical speaking text. The build also checks that all 15 recorded v3 losses improve on v2, and that every main slide contains a valid SVG figure with an accessible description.

Before presenting, verify keyboard navigation, small-window scaling, overview, speaker view and PDF layout in a browser with network access. Browser rendering and CDN loading could not be checked in the restricted editing environment.

## Inspect the artwork

The main figures are generated at build time and remain visible in overview, reduced-motion mode and print. They do not depend on animation timers. To export the figures as standalone SVGs:

```sh
python3 scripts/preview_visuals.py --output /tmp/wsc-visuals
```

Add `--png` if `rsvg-convert` is installed. Use `--slides prediction routing accepted` to export specific figures. These are artwork previews, not browser screenshots. All 29 figures were rasterized and visually reviewed during the redesign; label collisions found in that review were corrected.
