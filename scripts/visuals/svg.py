"""Small SVG drawing primitives shared by the presentation's explanatory figures."""
from html import escape

TEAL = '#2ee6c5'
CORAL = '#ff6b5e'
AMBER = '#ffc24b'
SKY = '#60a5fa'
VIOLET = '#c4b5fd'
PURPLE = '#a855f7'
ROSE = '#fb7185'
FOAM = '#eef2ff'
MIST = '#a5b4d4'
NAVY = '#0b1936'
LINE = '#2c3f73'
DEEP = '#050b1c'


def num(value):
    return f'{value:+.2f}'.replace('-', '−')


class Canvas:
    def __init__(self, key, description, height=500):
        self.key = key
        self.height = height
        self._ship_idx = 0
        self.parts = [
            f'<svg class="story-visual" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 {height}" role="img" aria-labelledby="{key}-description">',
            f'<title id="{key}-description">{escape(description)}</title>',
            f'<defs><marker id="{key}-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="context-stroke"/></marker></defs>',
        ]

    def raw(self, markup):
        self.parts.append(markup)

    def text(self, x, y, value, size=26, color=FOAM, weight=400, anchor='start', cls=None):
        lines = str(value).split('\n')
        spans = ''.join(f'<tspan x="{x}" dy="{0 if i == 0 else size * 1.3}">{escape(s)}</tspan>' for i, s in enumerate(lines))
        cls_attr = f' class="{cls}"' if cls else ''
        self.raw(f'<text{cls_attr} x="{x}" y="{y}" fill="{color}" font-family="Inter, sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{spans}</text>')

    def rect(self, x, y, w, h, fill=NAVY, stroke=LINE, radius=16, dash=None, cls=None, delay=None):
        dashed = f' stroke-dasharray="{dash}"' if dash else ''
        classes = []
        if dash:
            classes.append('svg-dash-flow')
        if cls:
            classes.append(cls)
        cls_attr = f' class="{" ".join(classes)}"' if classes else ''
        style_attr = f' style="animation-delay:{delay:.2f}s"' if delay is not None else ''
        opacity_attr = ' fill-opacity="0.68"' if fill == NAVY else (' fill-opacity="0.82"' if fill == DEEP else '')
        self.raw(f'<rect{cls_attr}{style_attr} x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}"{opacity_attr} stroke="{stroke}" stroke-width="2"{dashed}/>')

    def line(self, x1, y1, x2, y2, color=LINE, width=3, dash=None, arrow=False, cls=None, delay=None):
        dashed = f' stroke-dasharray="{dash}"' if dash else ''
        end = f' marker-end="url(#{self.key}-arrow)"' if arrow else ''
        classes = []
        path_len = ''
        if dash:
            classes.append('svg-dash-flow')
        elif arrow or cls == 'svg-draw':
            path_len = ' pathLength="1"'
            if cls != 'svg-draw':
                classes.append('svg-draw')
        if cls:
            classes.append(cls)
        cls_attr = f' class="{" ".join(classes)}"' if classes else ''
        style_attr = f' style="animation-delay:{delay:.2f}s"' if delay is not None else ''
        self.raw(f'<line{cls_attr}{style_attr}{path_len} x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"{dashed}{end}/>')

    def path(self, d, color=TEAL, width=4, dash=None, fill='none', arrow=False, cls=None, delay=None):
        dashed = f' stroke-dasharray="{dash}"' if dash else ''
        end = f' marker-end="url(#{self.key}-arrow)"' if arrow else ''
        classes = []
        path_len = ''
        if dash:
            classes.append('svg-dash-flow')
        elif fill == 'none' and (arrow or cls == 'svg-draw'):
            path_len = ' pathLength="1"'
            if cls != 'svg-draw':
                classes.append('svg-draw')
        if cls:
            classes.append(cls)
        cls_attr = f' class="{" ".join(classes)}"' if classes else ''
        style_attr = f' style="animation-delay:{delay:.2f}s"' if delay is not None else ''
        self.raw(f'<path{cls_attr}{style_attr}{path_len} d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"{dashed}{end}/>')

    def circle(self, x, y, r=10, fill=TEAL, stroke=None, cls=None, delay=None):
        cls_attr = f' class="{cls}"' if cls else ''
        style_attr = f' style="animation-delay:{delay:.2f}s"' if delay is not None else ''
        self.raw(f'<circle{cls_attr}{style_attr} cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke or fill}" stroke-width="3"/>')

    def port(self, x, y, name, color=FOAM, below=True):
        self.raw(f'<circle class="port-ping" cx="{x}" cy="{y}" r="13" fill="none" stroke="{color}" stroke-width="2"/>')
        self.circle(x, y, 13, DEEP, color, cls='svg-pop')
        self.text(x, y + (42 if below else -28), name, 23, color, 600, 'middle')

    def tag(self, x, y, label, color=TEAL, width=240, delay=None):
        style_attr = f' style="animation-delay:{delay:.2f}s"' if delay is not None else ''
        self.raw(f'<g class="svg-pop"{style_attr}>')
        self.rect(x, y, width, 44, DEEP, color, 9)
        self.text(x + width / 2, y + 29, label, 22, color, 600, 'middle')
        self.raw('</g>')

    def _ship_artwork(self, loaded=True, color=FOAM, delay=None):
        if delay is None:
            delay = (self._ship_idx * 0.37) % 2.4
            self._ship_idx += 1
        self.raw(f'<g class="ship-hull" style="animation-delay:{-delay:.2f}s">')
        self.raw(f'<line class="ship-wake" x1="-18" y1="98" x2="26" y2="98" stroke="{VIOLET}" stroke-width="3" stroke-linecap="round"/>')
        self.raw(f'<path d="M10 70 H210 L188 104 H32 Z" fill="{color}" stroke="{color}" stroke-width="1" stroke-linejoin="round"/>')
        self.raw('<rect x="150" y="22" width="34" height="48" rx="3" fill="#cfd8f6" stroke="#cfd8f6" stroke-width="2"/>')
        self.raw(f'<rect x="156" y="28" width="22" height="8" rx="0" fill="{NAVY}" stroke="{NAVY}" stroke-width="2"/>')
        if loaded:
            for xx, yy, c in [(30, 46, CORAL), (56, 46, TEAL), (82, 46, AMBER), (108, 46, SKY), (43, 22, PURPLE), (69, 22, ROSE), (95, 22, SKY)]:
                self.raw(f'<rect x="{xx}" y="{yy}" width="24" height="24" rx="1" fill="{c}" stroke="{c}" stroke-width="2"/>')
        else:
            self.raw(f'<rect x="30" y="58" width="24" height="12" rx="1" fill="{PURPLE}" stroke="{PURPLE}" stroke-width="2"/>')
        self.raw('</g>')

    def ship(self, x, y, width=100, loaded=True, color=FOAM, drift=0, dur=4.6):
        # Adapted from the original presentation's container-vessel symbol, with wave rocking and optional lane drift.
        scale = width / 220
        self.raw(f'<g class="svg-ship" transform="translate({x} {y}) scale({scale:.4f})">')
        if drift:
            dx = drift / scale
            self.raw('<g class="motion-drift">')
            self.raw(f'<animateTransform attributeName="transform" type="translate" values="0 0; {dx:.1f} 0; 0 0" keyTimes="0; 0.5; 1" calcMode="spline" keySplines="0.42 0 0.58 1; 0.42 0 0.58 1" dur="{dur:.1f}s" repeatCount="indefinite"/>')
            self._ship_artwork(loaded=loaded, color=color)
            self.raw('</g>')
        else:
            self._ship_artwork(loaded=loaded, color=color)
        self.raw('</g>')

    def sail_ship(self, path_d, static_x, static_y, width=100, loaded=True, color=FOAM, dur=9.0, begin=0.0, extra_begins=()):
        """Render a static fallback ship for print/overview and live sailing vessel(s) along path_d."""
        scale = width / 220
        self.raw(f'<g class="static-fallback" transform="translate({static_x} {static_y}) scale({scale:.4f})">')
        self._ship_artwork(loaded=loaded, color=color)
        self.raw('</g>')
        for idx, start in enumerate((begin, *extra_begins)):
            is_loaded = loaded if idx == 0 else (idx % 2 == 0 or loaded)
            self.raw('<g class="motion-actor" opacity="0">')
            self.raw(f'<animateMotion path="{path_d}" dur="{dur:.2f}s" begin="{start:.2f}s" repeatCount="indefinite" calcMode="linear"/>')
            self.raw(f'<g transform="translate({-width * 0.5:.1f} {-width * 0.42:.1f}) scale({scale:.4f})">')
            self._ship_artwork(loaded=is_loaded, color=color)
            self.raw('</g></g>')

    def shift_ship(self, x_from, x_to, y, width=100, loaded=True, color=FOAM, y_from=None, dur=8.2):
        """Animate a vessel adjusting from x_from (bunched/queued) to x_to (spaced/berthed), with static fallback at x_to."""
        scale = width / 220
        yf = y if y_from is None else y_from
        self.raw(f'<g class="static-fallback" transform="translate({x_to} {y}) scale({scale:.4f})">')
        self._ship_artwork(loaded=loaded, color=color)
        self.raw('</g>')
        self.raw('<g class="motion-actor" opacity="0"><g>')
        self.raw(
            f'<animateTransform attributeName="transform" type="translate" '
            f'values="{x_from} {yf};{x_from} {yf};{x_to} {y};{x_to} {y};{x_from} {yf}" '
            f'keyTimes="0;0.08;0.38;0.86;1" calcMode="spline" '
            f'keySplines="0 0 1 1;0.22 0.8 0.25 1;0 0 1 1;0.4 0 0.6 1" '
            f'dur="{dur:.2f}s" repeatCount="indefinite"/>'
        )
        self.raw(f'<g transform="scale({scale:.4f})">')
        self._ship_artwork(loaded=loaded, color=color)
        self.raw('</g></g></g>')

    def flow_dot(self, path_d, color=TEAL, r=5, dur=4.2, begin=0.0):
        """Ambient signal/cargo pulse moving along a route, flowchart branch or trajectory."""
        self.raw(f'<circle class="motion-actor route-pulse" opacity="0" r="{r}" fill="{color}">')
        self.raw(f'<animateMotion path="{path_d}" dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite" calcMode="linear"/>')
        self.raw('</circle>')

    def container(self, x, y, w=42, color=AMBER):
        self.raw('<g class="svg-bob">')
        self.rect(x, y, w, w * .65, color, color, 3)
        for i in (1, 2, 3):
            self.line(x + w * i / 4, y + 5, x + w * i / 4, y + w * .65 - 5, DEEP, 1)
        self.raw('</g>')

    def cross(self, x, y, color=CORAL, r=10):
        self.raw('<g class="svg-alert-pulse">')
        self.line(x - r, y - r, x + r, y + r, color, 4)
        self.line(x - r, y + r, x + r, y - r, color, 4)
        self.raw('</g>')

    def check(self, x, y, color=TEAL):
        self.path(f'M{x - 10} {y} l7 8 l17 -21', color, 4, cls='svg-draw', delay=0.45)

    def axis(self, x1, x2, y, low, high, ticks, title=None):
        self.line(x1, y, x2, y, MIST, 2)
        for t in ticks:
            x = x1 + (t - low) / (high - low) * (x2 - x1)
            self.line(x, y - 6, x, y + 6, MIST, 2)
            label = f'+{t}' if t > 0 else str(t).replace('-', '−')
            self.text(x, y + 31, label, 19, MIST, anchor='middle')
        if title:
            self.text((x1 + x2) / 2, y + 62, title, 21, FOAM, 600, anchor='middle')
        return lambda v: x1 + (v - low) / (high - low) * (x2 - x1)

    def y_axis(self, x, y_top, y_bottom, low, high, ticks, title=None, invert=False):
        """Draw a vertical data axis. When invert=True, smaller values sit lower (e.g., negative CRL down)."""
        self.line(x, y_top, x, y_bottom, MIST, 2)
        mapper = (
            (lambda v: y_top + (high - v) / (high - low) * (y_bottom - y_top))
            if not invert
            else (lambda v: y_top + (v - low) / (high - low) * (y_bottom - y_top))
        )
        for t in ticks:
            yy = mapper(t)
            self.line(x - 6, yy, x + 6, yy, MIST, 2)
            label = f'+{t}' if t > 0 else str(t).replace('-', '−')
            self.text(x - 12, yy + 6, label, 18, MIST, anchor='end')
        if title:
            ym = (y_top + y_bottom) / 2
            tx = x - 64
            self.raw(
                f'<text x="{tx}" y="{ym:.1f}" fill="{FOAM}" font-family="Inter, sans-serif" '
                f'font-size="20" font-weight="600" text-anchor="middle" '
                f'transform="rotate(-90 {tx} {ym:.1f})">{escape(title)}</text>'
            )
        return mapper

    def finish(self):
        return '\n'.join(self.parts + ['</svg>'])
