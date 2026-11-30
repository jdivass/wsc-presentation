# WSC presentation

An English presentation for the Universidad del Valle de Guatemala team, adapted from `presentation_blind_round_EN.html` and the WSC presentation script. The original visual design and diagrams are retained; the full script is included in the speaker notes.

## Presenting

Serve this directory locally, for example:

```sh
python3 -m http.server 8000
```

Open <http://localhost:8000/presentation_blind_round_EN.html>. Use the arrow keys or on-screen controls to move between slides, **S** to open the speaker view, **F** for fullscreen, and **Esc** for the slide overview. The URL tracks the current slide.

Reveal.js 5.2.1, its notes plugin, and Google Fonts are loaded from public CDNs, so an internet connection is required when presenting. The university logo is stored locally; the diagrams are inline SVG in the slide markup.

## Project structure

- `presentation_blind_round_EN.html` — slide content, diagrams, and speaker notes.
- `assets/css/presentation.css` — visual theme and animations.
- `assets/js/presentation.js` — presentation initialization and diagram behavior.
- `assets/images/uvg-logo.jpg` — university logo.

Edit the HTML for slide content and notes, the stylesheet for appearance, and the JavaScript for interactive behavior.
