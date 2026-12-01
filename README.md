# WSC presentation

English Reveal.js presentation for Universidad del Valle de Guatemala. It preserves the original ocean palette, typography, translucent cards, shipping illustrations and animations.

The **29 main slides** follow the five speakers in the user-provided script revision dated November 29, 2026, with every spoken paragraph included once and in order in the speaker notes. The script allocates 20 minutes: Omar 2:45, Andrés 3:30, Julián 6:00, Alejandro 3:00 and Marcelo 4:45. Slides advance manually.

Every main slide now contains an explanatory SVG figure. Mechanisms are shown with route diagrams, departure timelines, booking comparisons, berth-priority contributions and before/after fleet spacing. Results use the reported data in charts. Illustrative times, scores and positions are labelled as examples; the speaker notes retain the full script.

The **13 backup slides** cover the technical report's simulator rules, network, Round 2 events, delivered parameters, scenarios, experiments, complete results, development history and delivery. A linked index follows the closing slide.

## Storyline and rehearsal schedule

| Speaker | Slides | Focus | Starts | Planned duration |
| --- | --- | --- | --- | --- |
| Omar | 1–4 | Challenge, four observations, loss measure | 0:00 | 2:45 |
| Andrés | 5–8 | Tailored starting point, principles, architecture, three versions | 2:45 | 3:30 |
| Julián | 9–16 | Understand → predict → route cargo → manage vessels | 6:15 | 6:00 |
| Alejandro | 17–20 | Test bench, method, rejected ideas, accepted combination | 12:15 | 3:00 |
| Marcelo | 21–29 | Results, lessons, limitations, next steps, closing | 15:15 | 4:45 |

Speaker notes retain every spoken paragraph and handoff from the revised script. Each notes panel identifies its speaker's planned start and total slot. Timing is a rehearsal guide; slides advance manually.

The script contains approximately 2,449 words (whitespace count), about 18:50 at 130 words per minute before pauses and slide changes. Julián's 779 words use almost the full six-minute slot; rehearse that section closely. Report details supplement the talk, with fuller technical tables after the closing slide.

The storyline review corrected the opening greeting, kept Marcelo's four principal strategies in spoken order with the earlier tailored strategy as a separate comparison, made prediction updates and spacing safeguards explicit, and clarified that the reported ~12-point loss concerns the period around Piraeus's closure. All 15 data rows were checked against report Table 9; reported summary values follow Table 10.

## Run

Python 3 is sufficient; the build has no third-party dependencies.

```sh
python3 scripts/build.py
python3 -m http.server 8000
```

Open <http://localhost:8000/>. The build generates `index.html` so the server root opens the presentation. The existing `presentation_blind_round_EN.html` URL also works.

- **Left / Right / Space**: navigate.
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
  visuals/              SVG primitives and figures grouped by speaker/topic
  preview_visuals.py    Export standalone artwork previews
index.html                       Generated deck served at the site root
presentation_blind_round_EN.html  Identical generated deck at the original URL
```

Edit the source fragments, manifest or data, then run `python3 scripts/build.py`. Do not edit the generated deck directly. Notes are attached by paragraph ID; technical report page references appear on each slide and in its notes. Chart values and complete result tables are generated from `content/results.json`.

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

The build checks script coverage and order, paragraph ownership, one uninterrupted block per speaker, planned start times, a 20-minute total, backup slides after the main talk, unique slide IDs, result rows, local assets, backup links and generated-file freshness. It also checks that all 15 recorded v3 losses improve on v2, and that every main slide contains a valid SVG figure with an accessible description.

Before presenting, verify keyboard navigation, small-window scaling, overview, speaker view and PDF layout in a browser with network access. Browser rendering and CDN loading could not be checked in the restricted editing environment.

## Inspect the artwork

The main figures are generated at build time and remain visible in overview, reduced-motion mode and print. They do not depend on animation timers. To export the figures as standalone SVGs:

```sh
python3 scripts/preview_visuals.py --output /tmp/wsc-visuals
```

Add `--png` if `rsvg-convert` is installed. Use `--slides prediction routing accepted` to export specific figures. These are artwork previews, not browser screenshots. All 29 figures were rasterized and visually reviewed during the redesign; label collisions found in that review were corrected.
