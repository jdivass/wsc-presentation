"""Small SVG drawing primitives shared by the presentation's explanatory figures."""
from html import escape

TEAL = '#2ee6c5'
CORAL = '#ff6b5e'
AMBER = '#ffc24b'
SKY = '#5aa9ff'
FOAM = '#e8f3fb'
MIST = '#9fb9cf'
NAVY = '#0b2744'
LINE = '#1d4a72'
DEEP = '#03101d'


def num(value):
    return f'{value:+.2f}'.replace('-', '−')


class Canvas:
    def __init__(self, key, description, height=500):
        self.key = key
        self.height = height
        self.parts = [f'<svg class="story-visual" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 {height}" role="img" aria-labelledby="{key}-description">',
                      f'<title id="{key}-description">{escape(description)}</title>',
                      f'<defs><marker id="{key}-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="context-stroke"/></marker></defs>']

    def raw(self, markup):
        self.parts.append(markup)

    def text(self, x, y, value, size=26, color=FOAM, weight=400, anchor='start'):
        lines = str(value).split('\n')
        spans = ''.join(f'<tspan x="{x}" dy="{0 if i == 0 else size * 1.3}">{escape(s)}</tspan>' for i, s in enumerate(lines))
        self.raw(f'<text x="{x}" y="{y}" fill="{color}" font-family="Inter, sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{spans}</text>')

    def rect(self, x, y, w, h, fill=NAVY, stroke=LINE, radius=16, dash=None):
        dashed = f' stroke-dasharray="{dash}"' if dash else ''
        self.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="2"{dashed}/>')

    def line(self, x1, y1, x2, y2, color=LINE, width=3, dash=None, arrow=False):
        dashed = f' stroke-dasharray="{dash}"' if dash else ''
        end = f' marker-end="url(#{self.key}-arrow)"' if arrow else ''
        self.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"{dashed}{end}/>')

    def path(self, d, color=TEAL, width=4, dash=None, fill='none', arrow=False):
        dashed = f' stroke-dasharray="{dash}"' if dash else ''
        end = f' marker-end="url(#{self.key}-arrow)"' if arrow else ''
        self.raw(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"{dashed}{end}/>')

    def circle(self, x, y, r=10, fill=TEAL, stroke=None):
        self.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke or fill}" stroke-width="3"/>')

    def port(self, x, y, name, color=FOAM, below=True):
        self.circle(x, y, 13, DEEP, color)
        self.text(x, y + (42 if below else -28), name, 23, color, 600, 'middle')

    def tag(self, x, y, label, color=TEAL, width=240):
        self.rect(x, y, width, 44, DEEP, color, 9)
        self.text(x + width / 2, y + 29, label, 22, color, 600, 'middle')

    def ship(self, x, y, width=100, loaded=True, color=FOAM):
        # Adapted from the original presentation's container-vessel symbol.
        scale = width / 220
        self.raw(f'<g transform="translate({x} {y}) scale({scale})">')
        self.path('M10 70 H210 L188 104 H32 Z', color, 1, fill=color)
        self.rect(150, 22, 34, 48, '#cfe2f1', '#cfe2f1', 3)
        self.rect(156, 28, 22, 8, NAVY, NAVY, 0)
        if loaded:
            for xx, yy, c in [(30,46,CORAL),(56,46,TEAL),(82,46,AMBER),(108,46,SKY),(43,22,TEAL),(69,22,CORAL),(95,22,SKY)]:
                self.rect(xx, yy, 24, 24, c, c, 1)
        else:
            self.rect(30, 58, 24, 12, TEAL, TEAL, 1)
        self.raw('</g>')

    def container(self, x, y, w=42, color=AMBER):
        self.rect(x, y, w, w * .65, color, color, 3)
        for i in (1,2,3):
            self.line(x + w*i/4, y+5, x+w*i/4, y+w*.65-5, DEEP, 1)

    def cross(self, x, y, color=CORAL, r=10):
        self.line(x-r, y-r, x+r, y+r, color, 4)
        self.line(x-r, y+r, x+r, y-r, color, 4)

    def check(self, x, y, color=TEAL):
        self.path(f'M{x-10} {y} l7 8 l17 -21', color, 4)

    def axis(self, x1, x2, y, low, high, ticks):
        self.line(x1, y, x2, y, MIST, 2)
        for t in ticks:
            x = x1 + (t-low)/(high-low)*(x2-x1)
            self.line(x, y-6, x, y+6, MIST, 2)
            self.text(x,y+33, str(t).replace('-','−'),19,MIST,anchor='middle')
        return lambda v: x1+(v-low)/(high-low)*(x2-x1)

    def finish(self):
        return '\n'.join(self.parts + ['</svg>'])
