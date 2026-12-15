"""Small SVG writer shared by every documentation diagram.

Each diagram is a self-contained SVG that follows the reader's light or dark
theme through `prefers-color-scheme`. Colors belong to classes, so a diagram
never hardcodes a theme. The canvas is drawn at GitHub's content width, so a
font size in the file is the size the reader sees.
"""
from xml.sax.saxutils import escape

FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
# GitHub renders README and docs content about 880px wide.
DISPLAY_WIDTH = 880
MIN_FONT = 13

# class -> (light, dark)
RULES = {
    'bg': ("fill:#ffffff", "fill:#0d1117"),
    'tx': ("fill:#1f2328", "fill:#e6edf3"),
    'mu': ("fill:#59636e", "fill:#9198a1"),
    'halo': ("stroke:#ffffff", "stroke:#0d1117"),
    'ln': ("stroke:#59636e", "stroke:#9198a1"),
    'lnf': ("fill:#59636e", "fill:#9198a1"),
    'rf': ("stroke:#c0392b", "stroke:#ff8a7a"),
    'rff': ("fill:#c0392b", "fill:#ff8a7a"),
    'rtx': ("fill:#b02a1c", "fill:#ff9d8f"),
    'ok': ("stroke:#1a8062", "stroke:#4fc29c"),
    'sys': ("fill:#e6ebf3;stroke:#52688c", "fill:#232d40;stroke:#8da4cc"),
    'act': ("fill:#dbeafe;stroke:#2563c7", "fill:#1a2e55;stroke:#6aa0f5"),
    'met': ("fill:#d5f0e6;stroke:#1a8062", "fill:#15372d;stroke:#4fc29c"),
    'wf': ("fill:#fbe9c3;stroke:#a86d12", "fill:#3b2f15;stroke:#e0a84a"),
    'up': ("fill:#eadff6;stroke:#7550ab", "fill:#2c2342;stroke:#b494e2"),
    'host': ("fill:#ffffff;stroke:#6e7781;stroke-dasharray:6 4",
             "fill:#0d1117;stroke:#9198a1;stroke-dasharray:6 4"),
    'card': ("fill:#f6f8fa;stroke:#8c959f", "fill:#161b22;stroke:#6e7681"),
    'gen': ("fill:#f6f8fa;stroke:#8c959f;stroke-dasharray:2 3",
            "fill:#161b22;stroke:#6e7681;stroke-dasharray:2 3"),
    'zone': ("fill:none;stroke:#8c959f", "fill:none;stroke:#6e7681"),
    'zact': ("fill:#f1f7ff;stroke:#2563c7", "fill:#0f1a30;stroke:#6aa0f5"),
    'zfill': ("fill:#f6f8fa", "fill:#12171e"),
    'zs': ("stroke:#f6f8fa", "stroke:#12171e"),
    # the README heroes: a red "agent alone" row, a green "with Conditor" row, ask stops, expertise
    'rbg': ("fill:#fbf1ef", "fill:#241513"),
    'okbg': ("fill:#eef8f3", "fill:#11261f"),
    'okf': ("fill:#1a8062", "fill:#4fc29c"),
    'okt': ("fill:#135e48", "fill:#8fe0c2"),
    'icon': ("fill:#ffffff;stroke:#59636e", "fill:#0d1117;stroke:#9198a1"),
    'iconok': ("fill:#ffffff;stroke:#1a8062", "fill:#0d1117;stroke:#4fc29c"),
    'iconrf': ("fill:#ffffff;stroke:#c0392b", "fill:#0d1117;stroke:#ff8a7a"),
    'dot': ("fill:#d0d7de", "fill:#30363d"),
    'ask': ("fill:#fbe9c3;stroke:#a86d12", "fill:#3b2f15;stroke:#e0a84a"),
    'askt': ("fill:#7a4f0c", "fill:#f0c77a"),
    'metb': ("stroke:#cdb8ee", "stroke:#4a3a6b"),
    # capability tiers: deep is filled, standard outlined, light grey; a graded ticket has an orange ring
    'tdeep': ("fill:#7a4fd6;stroke:#7a4fd6", "fill:#a98bf0;stroke:#a98bf0"),
    'tstd': ("fill:#ffffff;stroke:#2563c7", "fill:#0d1117;stroke:#6aa0f5"),
    'tlite': ("fill:#eaeef2;stroke:#8c959f", "fill:#21262d;stroke:#6e7681"),
    'grd': ("fill:none;stroke:#c4440f", "fill:none;stroke:#ff8a5c"),
    'grdbg': ("fill:#fdf0e8;stroke:#c4440f", "fill:#2e1b12;stroke:#ff8a5c"),
    'grdt': ("fill:#a8390c", "fill:#ffa27e"),
}
# One color per work type, in the order of the work-type data: (light, dark).
WORK_TYPE_COLORS = (('#7a4fd6', '#a98bf0'), ('#2f6fe4', '#7ea6ff'), ('#11808c', '#3fc1cf'),
                    ('#c4440f', '#ff8a5c'), ('#2b8a3e', '#5cc777'), ('#9a6400', '#e0a84a'),
                    ('#cc2a52', '#ff7a98'), ('#8a5a44', '#c99a82'))
for _i, (_light, _dark) in enumerate(WORK_TYPE_COLORS):
    RULES[f'w{_i}'] = (f'stroke:{_light}', f'stroke:{_dark}')
    RULES[f'w{_i}f'] = (f'fill:{_light}', f'fill:{_dark}')
KIND_CLASS = {'system': 'sys', 'activity': 'act', 'method': 'met', 'workflow': 'wf'}


def css(theme='auto'):
    """`auto` follows the reader; `light` and `dark` force one theme for previews."""
    light = "".join(f".{k}{{{v[0]}}}" for k, v in RULES.items())
    dark = "".join(f".{k}{{{v[1]}}}" for k, v in RULES.items())
    if theme == 'light':
        return light
    if theme == 'dark':
        return light + dark
    return light + "@media (prefers-color-scheme:dark){" + dark + "}"


def text_width(value, size, weight=400):
    """Conservative width estimate for system-ui; used for layout and fit checks."""
    narrow = sum(value.count(c) for c in "ilj.,:;'|!()[] -/")
    wide = sum(value.count(c) for c in "mwMW")
    factor = 0.6 if weight >= 600 else 0.56
    return size * (factor * (len(value) - narrow - wide) + 0.3 * narrow + 0.85 * wide)


def wrap(value, size, width, weight=400):
    """Split prose into lines that fit `width` at `size`."""
    lines, current = [], ''
    for word in value.split():
        trial = f'{current} {word}'.strip()
        if current and text_width(trial, size, weight) > width:
            lines.append(current)
            current = word
        else:
            current = trial
    if current:
        lines.append(current)
    return lines


class Diagram:
    def __init__(self, name, width, height, title, desc):
        self.name, self.w, self.h, self.title, self.desc = name, width, height, title, desc
        self.parts = []
        self.fit_errors = []

    def raw(self, value):
        self.parts.append(value)

    def text(self, x, y, value, size=14, cls='tx', anchor='start', weight=400, extra='', limit=None):
        if size * DISPLAY_WIDTH / self.w < MIN_FONT:
            raise ValueError(f'{self.name}: "{value}" is {size}px; text must render at {MIN_FONT}px or more')
        if limit is not None and text_width(value, size, weight) > limit:
            self.fit_errors.append(f'{self.name}: "{value}" is wider than {limit:.0f}px')
        self.parts.append(
            f'<text x="{x:g}" y="{y:g}" class="{cls}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}"{extra}>{escape(value)}</text>')

    def lines(self, x, y, values, size=14, cls='tx', anchor='start', weight=400, step=None, limit=None):
        step = step or round(size * 1.35)
        for i, value in enumerate(values):
            self.text(x, y + i * step, value, size, cls, anchor, weight, limit=limit)
        return y + len(values) * step

    def rect(self, x, y, w, h, cls, r=8, stroke=1.5, extra=''):
        self.parts.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" class="{cls}" '
                          f'stroke-width="{stroke}"{extra}/>')

    def box(self, x, y, w, h, cls, title=None, sub=None, size=15, sub_size=13, r=8, stroke=1.5):
        """A rectangle with a centerd title and optional muted subtitle (str or list of lines)."""
        self.rect(x, y, w, h, cls, r, stroke)
        cx = x + w / 2
        subs = [sub] if isinstance(sub, str) else (sub or [])
        step = round(sub_size * 1.35)
        block = (size if title else 0) + len(subs) * step + (4 if title and subs else 0)
        top = y + (h - block) / 2
        if title:
            self.text(cx, top + size * 0.8, title, size, 'tx', 'middle', 600, limit=w - 12)
            top += size + 4
        for i, line in enumerate(subs):
            self.text(cx, top + sub_size * 0.8 + i * step, line, sub_size, 'mu', 'middle', limit=w - 12)

    def pill(self, x, y, label, cls='act', size=14, h=28, pad=12, weight=600, width=None):
        w = width or text_width(label, size, weight) + 2 * pad
        self.rect(x, y, w, h, cls, r=6, stroke=1.4)
        self.text(x + w / 2, y + h / 2 + size * 0.35, label, size, 'tx', 'middle', weight)
        return w

    def line(self, points, cls='ln', dash=None, end=True, start=False, width=1.6):
        path = "M" + " L".join(f"{a:g} {b:g}" for a, b in points)
        attrs = f' stroke-dasharray="{dash}"' if dash else ''
        if end:
            attrs += f' marker-end="url(#{self.name}-{"red" if cls == "rf" else "arrow"})"'
        if start:
            attrs += f' marker-start="url(#{self.name}-back)"'
        self.parts.append(f'<path d="{path}" class="{cls}" fill="none" stroke-width="{width}"{attrs} '
                          f'stroke-linejoin="round"/>')

    def heading(self, title, subtitle=None, x=24):
        self.text(x, 34, title, 21, 'tx', 'start', 700)
        if subtitle:
            self.text(x, 58, subtitle, 14, 'mu')

    def section(self, x, y, label):
        self.text(x, y, label.upper(), 13, 'tx', 'start', 700, ' letter-spacing="1.2"')

    def legend(self, x, y, items):
        """items: (class, label) for swatches, or ('->', label), ('-->', label), ('red', label)."""
        cx = x
        for kind, label in items:
            if kind in ('->', '-->', 'red', 'red--'):
                dash = '5 4' if '--' in kind else None
                self.line([(cx, y + 6), (cx + 28, y + 6)], 'rf' if kind.startswith('red') else 'ln', dash)
                cx += 34
            else:
                self.rect(cx, y, 18, 13, kind, r=3, stroke=1.4)
                cx += 24
            self.text(cx, y + 11, label, 13, 'mu')
            cx += text_width(label, 13) + 22

    def render(self, theme='auto'):
        n = self.name
        marker = ('<marker id="{id}" viewBox="0 0 10 10" refX="{rx}" refY="5" markerWidth="7" markerHeight="7" '
                  'orient="{o}"><path d="{d}" class="{c}"/></marker>')
        defs = (marker.format(id=f'{n}-arrow', rx=9, o='auto', d='M0 0L10 5L0 10z', c='lnf')
                + marker.format(id=f'{n}-red', rx=9, o='auto', d='M0 0L10 5L0 10z', c='rff')
                + marker.format(id=f'{n}-back', rx=1, o='auto-start-reverse', d='M10 0L0 5L10 10z', c='lnf'))
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                f'height="{self.h}" role="img" aria-labelledby="{n}-title {n}-desc" font-family="{FONT}">\n'
                f'<title id="{n}-title">{escape(self.title)}</title>\n'
                f'<desc id="{n}-desc">{escape(self.desc)}</desc>\n'
                f'<style>{css(theme)}</style>\n<defs>{defs}</defs>\n'
                f'<rect width="{self.w}" height="{self.h}" class="bg"/>\n')
        return head + "\n".join(self.parts) + "\n</svg>\n"
