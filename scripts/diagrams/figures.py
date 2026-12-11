"""The documentation diagrams: one function per image in docs/images/.

Layout and prose labels are written here. Skill names, kinds, phases, counts,
artifact types and the role matrix come from `model.Model`, so they follow the
metadata. Every canvas is 880 wide, GitHub's content width, and no text is
smaller than 13px.
"""
import math
import re

from model import GATES, PHASES, ROLES, STRATEGY_PHASES
from svg import KIND_CLASS, Diagram, text_width, wrap

W = 880
L, R = 24, 856          # left and right margins
CHIP = 13               # chip label size


def chip_class(model, name):
    row = model.skills[name]
    return 'up' if row['origin'] == 'upstream' else KIND_CLASS[row['kind']]


def chip_width(label, size=CHIP, pad=10):
    return text_width(label, size, 600) + 2 * pad


def flow(items, width, size=CHIP, gap=8):
    """Place chips left to right, wrapping at `width`: rows of (label, cls, x offset, w)."""
    rows, x = [[]], 0
    for label, cls in items:
        w = chip_width(label, size)
        if rows[-1] and x + w > width:
            rows.append([])
            x = 0
        rows[-1].append((label, cls, x, w))
        x += w + gap
    return rows


def draw_flow(d, x, y, rows, size=CHIP, h=26, row_gap=8, strong=()):
    for i, row in enumerate(rows):
        for label, cls, dx, w in row:
            d.pill(x + dx, y + i * (h + row_gap), label, cls, size, h, width=w)
            if label in strong:
                d.rect(x + dx, y + i * (h + row_gap), w, h, cls, r=6, stroke=3)
                d.text(x + dx + w / 2, y + i * (h + row_gap) + h / 2 + size * 0.35, label, size, 'tx',
                       'middle', 700)
    return y + len(rows) * (h + row_gap) - row_gap


def badge(d, x, y, n):
    d.raw(f'<circle cx="{x}" cy="{y}" r="12" class="bg ln" stroke-width="1.8"/>')
    d.text(x, y + 5, str(n), 14, 'tx', 'middle', 700)


# ----------------------------------------------------------------------------------------------
def conditor_overview(m):
    d = Diagram('conditor-overview', W, 610, 'Conditor in one picture',
                'Conditor is a methodology for coding agents from business strategy to operations. The strategy '
                'plugin covers strategy; the sdlc plugin covers product direction, delivery and operations. The core '
                'line holds the generic plugins and discipline packs; it reaches the technical stacks line only by '
                'capability. Every activity produces an artifact, the '
                'artifact carries evidence, and evidence can reopen a decision.')
    d.heading('Conditor in one picture', 'A methodology for coding agents, from business strategy to operations')
    stages = [('Strategy', 'where to play'), ('Product', 'what to build'), ('Delivery', 'how to build it'),
              ('Operations', 'how it runs')]
    bw = (R - L - 3 * 24) / 4
    for i, (title, sub) in enumerate(stages):
        x = L + i * (bw + 24)
        d.box(x, 78, bw, 56, 'zone', title, sub)
        if i < 3:
            d.line([(x + bw + 2, 106), (x + bw + 22, 106)])
    sdlc, strategy = m.plugin('sdlc'), m.plugin('strategy')
    d.box(L, 144, bw, 38, 'card', f'{strategy} · {m.count("strategy")} skills', size=14)
    d.box(L + bw + 24, 144, R - L - bw - 24, 38, 'card', f'{sdlc} · {m.count("sdlc")} skills', size=14)

    # the two lines
    top, h = 214, 200
    core, disciplines = m.core_plugins()
    cwid = 400
    d.rect(L, top, cwid, h, 'zfill zone', r=12)
    d.section(L + 18, top + 28, 'Core line')
    d.text(L + 120, top + 28, f'{len(core) + len(disciplines)} stack-neutral plugins', 13, 'mu')
    for i, name in enumerate(core):
        x, y = L + 18 + (i % 2) * 186, top + 46 + (i // 2) * 52
        d.box(x, y, 176, 40, 'card', name, size=14)
    dy = top + 46 + math.ceil(len(core) / 2) * 52 + 4
    d.text(L + 18, dy + 10, f'{len(disciplines)} discipline packs', 13, 'mu')
    d.lines(L + 18, dy + 32, wrap(', '.join(p.removesuffix('-development') for p in disciplines), 14, cwid - 36),
            14, 'tx', step=19, limit=cwid - 36)
    sx = L + cwid + 90
    d.rect(sx, top, R - sx, h, 'zfill zone', r=12)
    d.section(sx + 18, top + 28, 'Stacks line')
    families = m.stack_families()
    d.text(sx + 130, top + 28, f'{len(m.stack_plugins())} technical plugins', 13, 'mu')
    half = math.ceil(len(families) / 2)
    for i, (family, n) in enumerate(families):
        label = family + (f' ×{n}' if n > 1 else '')
        d.text(sx + 18 + (i // half) * 156, top + 58 + (i % half) * 24, label, 14, 'tx', limit=170)
    d.line([(L + cwid + 4, top + 80), (sx - 4, top + 80)], dash='5 4')
    d.text((L + cwid + sx) / 2, top + 106, 'only by', 13, 'mu', 'middle')
    d.text((L + cwid + sx) / 2, top + 123, 'capability', 13, 'mu', 'middle')
    d.text(L, top + h + 24, f'{len(m.plugins())} plugins, {m.count()} skills. Each plugin installs on its own; '
           f'{sdlc} is the default build.', 13, 'mu')

    # the spine
    y = 478
    d.section(L, y - 14, 'Every activity')
    spine = [('Activity', 'requested, with a stopping point', 'act'),
             ('Artifact', 'durable output in a known home', 'sys'),
             ('Evidence', 'what shows the work holds', 'card')]
    sw = 232
    gap = (R - L - 3 * sw) / 2
    for i, (title, sub, cls) in enumerate(spine):
        d.box(L + i * (sw + gap), y, sw, 62, cls, title, sub, size=16)
    for i, label in enumerate(('produces', 'carries')):
        x0 = L + sw + i * (sw + gap)
        d.line([(x0 + 2, y + 31), (x0 + gap - 2, y + 31)])
        d.text(x0 + gap / 2, y + 22, label, 13, 'mu', 'middle')
    ex, ax = L + 2 * (sw + gap) + sw / 2, L + sw / 2
    d.line([(ex, y + 64), (ex, y + 88), (ax, y + 88), (ax, y + 66)], 'rf', width=1.8)
    d.text(W / 2, y + 110, 'evidence can reopen a decision', 14, 'rtx', 'middle', 600)
    return d


# ----------------------------------------------------------------------------------------------
def lifecycle_intake(m):
    d = Diagram('lifecycle-intake', W, 560, 'How work moves from strategy to operations',
                'Strategy and product direction feed intake. Intake checks the Definition of Ready, assigns a risk '
                'tier and ends at ready, needs-clarification, escalate-to-product, deferred or rejected. Only ready '
                'work enters the seven delivery phases. Released software runs in operations, and operations '
                'evidence reopens product and strategy decisions.')
    d.heading('How work moves', 'From strategy, through one gate, to delivery and operations')
    intake = m.skill('intake', 'activity', 'sdlc')
    direction = m.skill('product-direction', 'method', 'sdlc')
    d.box(L, 84, 168, 76, 'zfill zone', 'Strategy', m.plugin('strategy') + ' plugin', size=16)
    d.box(L + 196, 84, 168, 76, 'zfill zone', 'Product', direction, size=16)
    d.line([(L + 170, 122), (L + 194, 122)])
    gx, gw = L + 392, R - L - 392
    d.line([(L + 366, 122), (gx - 2, 122)])
    d.rect(gx, 78, gw, 150, 'act', r=10, stroke=2.4)
    d.text(gx + 18, 104, intake, 17, 'tx', 'start', 700)
    d.text(gx + 82, 104, 'Definition of Ready, risk tier R0–R3', 13, 'mu')
    x = gx + 18
    for label in ('needs-clarification', 'escalate-to-product'):
        x += d.pill(x, 118, label, 'bg zone', 14, weight=400) + 10
    x = gx + 18
    for label in ('deferred', 'rejected'):
        x += d.pill(x, 154, label, 'bg zone', 14, weight=400) + 10
    rx = gx + gw - 18 - chip_width('ready', 15, 14)
    d.pill(rx, 154, 'ready', 'bg ok', 15, 30, 14, 700)
    d.raw(f'<rect x="{rx:g}" y="154" width="{chip_width("ready", 15, 14):g}" height="30" rx="6" '
          f'class="ok" fill="none" stroke-width="2.4"/>')
    d.text(gx + 18, 214, 'Only ready continues; the rest go back with a reason.', 13, 'mu')
    rcx = rx + chip_width('ready', 15, 14) / 2

    # delivery
    top = 262
    d.line([(rcx, 186), (rcx, top - 2)], width=2.2)
    d.rect(L, top, R - L, 108, 'zfill zone', r=10)
    d.section(L + 18, top + 26, 'Delivery')
    d.text(L + 110, top + 26, 'seven phases; enter where an outcome is missing', 13, 'mu')
    names = [p.capitalize() for p in PHASES]
    widths = [chip_width(n, 14, 8) for n in names]
    gap = (R - L - 36 - sum(widths)) / (len(names) - 1)
    x = L + 18
    for i, (name, w) in enumerate(zip(names, widths)):
        d.pill(x, top + 44, name, 'act', 14, 32, 8, width=w)
        if i < len(names) - 1:
            d.line([(x + w + 1, top + 60), (x + w + gap - 1, top + 60)], width=1.3)
        x += w + gap
    d.text(L + 18, top + 96, 'A failed test or review sends work back to an earlier phase.', 13, 'mu')

    # operations
    otop = top + 150
    d.line([(W / 2, top + 110), (W / 2, otop - 2)], width=2.2)
    d.text(W / 2 + 10, top + 132, 'released software runs as a service', 13, 'tx', 'start', 600)
    d.rect(L, otop, R - L, 76, 'zfill zone', r=10)
    d.section(L + 18, otop + 26, 'Operations')
    d.text(L + 18, otop + 52, 'incidents, postmortems, operations reviews, upkeep, product feedback', 14, 'tx')
    # feedback
    d.line([(L, otop + 38), (10, otop + 38), (10, 70), (L + 84, 70), (L + 84, 82)], 'rf', width=1.8)
    d.line([(L + 84, 70), (L + 280, 70), (L + 280, 82)], 'rf', width=1.8)
    d.text(L, otop + 104, 'Red: operations evidence reopens product and strategy decisions.', 13, 'rtx', 'start', 600)
    return d


# ----------------------------------------------------------------------------------------------
def lifecycle_cycle(m):
    d = Diagram('lifecycle-cycle', W, 780, 'The lifecycle as a loop',
                'Seven phases run clockwise from planning to maintenance, each listing the sdlc activities whose '
                'metadata places them there. Review is the gate on the step from implementation to testing. '
                'Intake is the way in from product and strategy. '
                'Methods in the center deepen any phase. Maintenance feeds back to '
                'product and strategy; operating evidence reopens requirements, and a failed test reopens design.')
    d.heading('The lifecycle as a loop', 'Outcomes, not stage gates: enter where something is missing')
    intake = m.skill('intake', 'activity', 'sdlc')
    gates = {m.gate(name): (PHASES.index(a), PHASES.index(b)) for name, (a, b) in GATES.items()}
    cx, cy, rx, ry, bw = 440, 400, 302, 222, 220
    boxes = []
    for i, phase in enumerate(PHASES):
        acts = [a for a in m.phase_activities(phase) if a != intake and a not in gates]
        lines = []
        for a in acts:
            if lines and text_width(lines[-1] + ', ' + a, 13) <= bw - 20:
                lines[-1] += ', ' + a
            else:
                lines.append(a)
        h = 32 + 18 * max(1, len(lines))
        a = math.radians(-90 + i * 360 / 7)
        boxes.append((cx + rx * math.cos(a), cy + ry * math.sin(a), h, phase.capitalize(), lines))

    def edge(i, j):
        (x1, y1, h1, *_), (x2, y2, h2, *_) = boxes[i], boxes[j]

        def clip(x, y, h, dx, dy):
            t = min((bw / 2 + 4) / abs(dx) if dx else 1e9, (h / 2 + 4) / abs(dy) if dy else 1e9)
            return (x + dx * t, y + dy * t)
        return [clip(x1, y1, h1, x2 - x1, y2 - y1), clip(x2, y2, h2, x1 - x2, y1 - y2)]

    gated = {frm: name for name, (frm, to) in gates.items()}
    for i in range(7):
        if i not in gated:
            d.line(edge(i, (i + 1) % 7), width=2)
    bottom = max(y + h / 2 for _, y, h, *_ in boxes)
    for i, name in gated.items():
        # the transition dips below the two boxes and passes through the gate
        (x1, y1, h1, *_), (x2, y2, h2, *_) = boxes[i], boxes[(i + 1) % 7]
        gy = bottom + 34
        gw = chip_width(name, 14, 14)
        gx = (x1 + x2) / 2 - gw / 2
        d.line([(x1 - 50, y1 + h1 / 2 + 2), (x1 - 50, gy), (gx + gw + 2, gy)], width=2, end=False)
        d.line([(gx - 2, gy), (x2 + 50, gy), (x2 + 50, y2 + h2 / 2 + 4)], width=2)
        d.pill(gx, gy - 15, name, 'act', 14, 30, 14)
        d.rect(gx, gy - 15, gw, 30, 'act', r=6, stroke=3)
        d.text(gx + gw / 2, gy + 5, name, 14, 'tx', 'middle', 700)
        d.text(gx + gw / 2, gy + 36, f'gate: closes {PHASES[i]} before merge', 13, 'mu', 'middle')
    for i, (x, y, h, name, lines) in enumerate(boxes):
        d.rect(x - bw / 2, y - h / 2, bw, h, 'zfill zone')
        d.text(x, y - h / 2 + 22, name, 15, 'tx', 'middle', 700)
        d.lines(x, y - h / 2 + 42, lines, 13, 'tx', 'middle', step=18, limit=bw - 4)
        badge(d, x - bw / 2 + 2, y - h / 2 + 2, i + 1)

    # center: methods
    methods = m.select('sdlc', 'method', origin='local')
    examples = [m.skill(n, 'method', 'sdlc') for n in
                ('requirements-engineering', 'software-architecture', 'software-security', 'testing-resilience')]
    my0 = max(cy - 62, boxes[6][1] + boxes[6][2] / 2 + 16)   # clear of the maintenance box
    d.box(cx - 130, my0, 260, 124, 'met')
    d.text(cx, my0 + 26, 'Methods deepen any phase', 15, 'tx', 'middle', 700)
    d.lines(cx, my0 + 48, examples, 13, 'tx', 'middle', step=17)
    d.text(cx, my0 + 116, f'and {len(methods) - len(examples)} more', 13, 'mu', 'middle')

    # entry
    px, py = boxes[0][0], boxes[0][1] - boxes[0][2] / 2
    d.box(L, 76, 176, 44, 'zfill zone', 'Product, strategy', size=14)
    d.box(L + 206, 76, 110, 44, 'act', intake, size=15)
    d.line([(L + 178, 98), (L + 204, 98)])
    d.line([(L + 318, 98), (px, 98), (px, py - 4)])

    # feedback and reopens
    mx, my, mh = boxes[6][0], boxes[6][1], boxes[6][2]
    d.line([(mx - 70, my - mh / 2 - 2), (mx - 70, 122)], 'rf', width=1.8)
    d.text(mx - 62, 150, 'feedback', 13, 'rtx', 'start', 600)
    qx, qy, qh = boxes[1][0], boxes[1][1], boxes[1][2]
    ly = min(my + mh / 2, qy + qh / 2) - 12
    d.line([(mx + bw / 2 + 2, ly), (qx - bw / 2 - 4, ly)], 'rf', dash='5 4', width=1.8)
    d.text(cx, ly + 20, 'evidence reopens requirements', 13, 'rtx', 'middle', 600)
    t, g = boxes[4], boxes[2]
    d.line([(t[0] + 60, t[1] - t[2] / 2 - 4), (g[0] - 80, g[1] + g[2] / 2 + 4)], 'rf', dash='5 4', width=1.8)
    d.text(g[0] - 20, g[1] + g[2] / 2 + 42, 'a failed test', 13, 'rtx', 'start', 600)
    d.text(g[0] - 20, g[1] + g[2] / 2 + 59, 'reopens design', 13, 'rtx', 'start', 600)

    # every sdlc activity sits in one phase (the validator rejects a cross-phase activity)
    if m.phase_activities('cross-phase'):
        raise ValueError('an sdlc activity is cross-phase; place it in a phase')
    end = int(bottom + (34 + 36 + 12 if gated else 30))
    d.legend(L, end + 24, [('zfill zone', 'phase'), ('act', 'activity'), ('met', 'method'), ('->', 'next'),
                           ('red--', 'reopens'), ('red', 'feedback')])
    d.h = int(end + 50)
    return d


# ----------------------------------------------------------------------------------------------
def lifecycle_threads(m):
    d = Diagram('lifecycle-threads', W, 600, 'Parallel threads with one focus',
                'Requirements, design, implementation, testing and operations run as threads that start and end at '
                'different times. One thread has focus; the others stay open. Evidence in a later thread can '
                'reopen an earlier decision.')
    d.heading('Parallel threads, one focus', 'Threads overlap, and evidence sends work back')
    lanes = [('Requirements', 'outcome, acceptance', 210, 448, 836),
             ('Design', 'options, decision', 278, 559, 836),
             ('Implementation', 'build and check', 371, 737, 737),
             ('Testing', 'evidence, findings', 440, 771, 771),
             ('Operations', 'release, observe', 635, R, R)]
    y0, dy = 132, 84
    fx = 638
    for i, (name, sub, a, b, c) in enumerate(lanes):
        y = y0 + i * dy
        if i % 2 == 0:
            d.rect(L, y - 34, R - L, dy - 6, 'zfill', r=6, stroke=0)
        d.text(L + 12, y - 4, name, 15, 'tx', 'start', 700)
        d.text(L + 12, y + 15, sub, 13, 'mu')
        d.rect(a, y - 15, b - a, 30, 'act', stroke=4 if name == 'Implementation' else 1.5)
        if c > b:
            d.line([(b, y), (c, y)], dash='4 4', end=False)
    d.raw(f'<line x1="{fx}" y1="96" x2="{fx}" y2="{y0 + 4 * dy + 26}" class="ln" stroke-width="1.2" '
          'stroke-dasharray="2 4"/>')
    d.rect(fx - 94, 72, 188, 28, 'bg ln', r=14, stroke=2)
    d.text(fx, 91, 'focus: implementation', 13, 'tx', 'middle', 700)

    def reopen(x, frm, to, label, side):
        d.line([(x, y0 + frm * dy - 14), (x, y0 + to * dy + 20)], 'halo', end=False, width=7)
        d.line([(x, y0 + frm * dy - 16), (x, y0 + to * dy + 16)], 'rf', width=1.9)
        ly = y0 + to * dy + 40
        anchor, lx = ('end', x - 8) if side == 'left' else ('start', x + 8)
        d.lines(lx, ly, label, 13, 'rtx', anchor, 600, step=17)
    reopen(405, 2, 0, ['a contradiction', 'reopens the decision'], 'left')
    reopen(516, 3, 1, ['a missing state', 'reopens design'], 'right')
    reopen(800, 4, 0, ['operating evidence', 'reopens requirements'], 'left')
    base = y0 + 4 * dy + 50
    d.line([(210, base), (R, base)], width=1.4)
    d.text((210 + R) / 2, base + 22, 'time, in no fixed order', 13, 'mu', 'middle')
    d.text(L, base + 56, 'A solid bar is active work. A dashed tail is a thread that stays open and can be reopened.',
           13, 'tx')
    d.legend(L, base + 76, [('act', 'thread'), ('red', 'reopen')])
    d.h = base + 104
    return d


# ----------------------------------------------------------------------------------------------
def starting_situations(m):
    d = Diagram('starting-situations', W, 800, 'Starting situations',
                'Six common starting situations from the SDLC guide, the activities each passes through, the '
                'methods it consults and where it stops.')
    d.heading('Starting situations', 'Reuse accepted context; reopen only the decisions affected')
    s = m.skill
    rows = [
        ('Company product request',
         [s('intake'), s('analyze'), s('design'), s('implement'), s('test'), s('review'), s('release')], '→',
         [s('product-direction'), s('requirements-engineering')], 'each activity at its own point; later ones as authorized'),
        ('Refactor or rearchitecture', [s('analyze'), s('design'), s('implement')], '→',
         [s('software-architecture'), s('domain-modeling')], 'compatible increments with rollback and checks'),
        ('Agent-assisted feature or new app', [s('plan'), s('analyze'), s('design'), s('implement')], '→',
         [s('product-direction')], 'each activity at its own point; a new product takes the greenfield path'),
        ('Known bug or narrow change', [s('fix')], '→', [s('diagnosing-bugs')],
         'reproduced, repaired and verified; no new specification'),
        ('Incident or operational drift', [s('run-incident-response'), s('run-postmortem'), s('improve')], '→',
         [s('testing-resilience')], 'service restored, learning recorded; follow-up only when warranted'),
        ('Exploration, security review or architecture question', [s('harden'), s('review')], 'or',
         [s('research'), s('software-security'), s('software-architecture')], 'the requested analysis; no implementation'),
    ]
    rx = 252
    y = 82
    for i, (title, acts, sep, meths, stop) in enumerate(rows):
        title_lines = wrap(title, 15, rx - L - 30, 700)
        stop_lines = wrap('Stops at: ' + stop, 13, R - rx - 8)
        h = 18 + 26 + 10 + 26 + 10 + 18 * len(stop_lines) + 8
        if i % 2 == 0:
            d.rect(L, y, R - L, h, 'zfill', r=6, stroke=0)
        d.lines(L + 12, y + 28, title_lines, 15, 'tx', 'start', 700, step=19)
        x = rx
        sep_w = 18 if sep == '→' else 26
        for k, a in enumerate(acts):
            w = d.pill(x, y + 12, a, chip_class(m, a), CHIP, 26, 10)
            if k < len(acts) - 1:
                if sep == '→':
                    d.line([(x + w + 2, y + 25), (x + w + sep_w - 2, y + 25)], width=1.3)
                else:
                    d.text(x + w + sep_w / 2, y + 30, 'or', 13, 'mu', 'middle')
            x += w + sep_w
            if x > R + 1:
                d.fit_errors.append(f'starting-situations: row "{title}" overflows')
        d.text(rx, y + 67, 'consults', 13, 'mu')
        x = rx + 62
        for a in meths:
            x += d.pill(x, y + 48, a, chip_class(m, a), CHIP, 26, 10) + 8
        d.lines(rx, y + 98, stop_lines, 13, 'tx', step=18)
        y += h + 6
    d.text(L, y + 16, 'Work from a factory queue enters through intake first.', 13, 'mu')
    d.legend(L, y + 34, [('act', 'activity'), ('met', 'method'), ('up', 'upstream method')])
    d.h = int(y + 62)
    return d


# ----------------------------------------------------------------------------------------------
def roles_lifecycle(m):
    matrix = m.roles()
    d = Diagram('roles-lifecycle', W, 700, 'Roles across the lifecycle',
                'A matrix of company roles against the strategy step and the seven phases, read from the roles '
                'table in the SDLC guide. A filled label means the role leads the phase; a ring means it '
                'contributes evidence or constraints.')
    d.heading('Who leads, who contributes', 'Typical contributions; one person can cover several roles')
    heads = {'Founder or strategist': ['Founder or', 'strategist'], 'Product manager': ['Product', 'manager'],
             'Security engineer': ['Security', 'engineer']}
    lw = 230
    cw = (R - L - lw) / len(ROLES)
    for j, role in enumerate(ROLES):
        x = L + lw + j * cw + cw / 2
        d.lines(x, 92, heads.get(role, [role]), 13, 'tx', 'middle', 700, step=17, limit=cw)
    y = 124
    for i, (phase, marks) in enumerate(matrix.items()):
        if phase.lower() == 'strategy':
            acts = [f'{len(m.select("strategy", "activity"))} strategy activities']
        else:
            acts = m.phase_activities(phase.lower())
        lines = wrap(', '.join(acts), 13, lw - 20)
        if len(lines) > 2:
            short = f'{len(acts)} run-* activities' if all(a.startswith('run-') for a in acts) else \
                f'{acts[0]} and {len(acts) - 1} more'
            lines = wrap(short, 13, lw - 20)
        rh = 50 + 15 * len(lines)
        if i % 2 == 0:
            d.rect(L, y, R - L, rh - 4, 'zfill', r=6, stroke=0)
        d.text(L + 12, y + 22, phase, 15, 'tx', 'start', 700)
        d.lines(L + 12, y + 40, lines, 13, 'mu', step=15, limit=lw - 16)
        for j, role in enumerate(ROLES):
            x, yy = L + lw + j * cw + cw / 2, y + (rh - 4) / 2
            if marks.get(role) == 'lead':
                d.rect(x - 30, yy - 12, 60, 24, 'act', r=12, stroke=1.6)
                d.text(x, yy + 4.5, 'leads', 13, 'tx', 'middle', 700)
            elif marks.get(role) == 'contributes':
                d.raw(f'<circle cx="{x:g}" cy="{yy:g}" r="8" class="bg ln" stroke-width="2"/>')
        y += rh
    d.legend(L, y + 14, [('act', 'leads the phase')])
    d.raw(f'<circle cx="{L + 170}" cy="{y + 20}" r="7" class="bg ln" stroke-width="2"/>')
    d.text(L + 184, y + 25, 'contributes evidence or constraints', 13, 'mu')
    d.text(L, y + 54, 'Two leads mean a shared decision, not that both sign everything.', 13, 'tx')
    d.h = y + 72
    return d


# ----------------------------------------------------------------------------------------------
def plane_roles(m):
    text = (m.root / 'plugins/sdlc/skills/artifacts/references/model.md').read_text()
    roles = {}
    for line in text.split('## Planes are roles, not storage', 1)[1].splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) >= 2 and cells[0] not in ('Plane', '') and not set(cells[0]) <= set('- '):
            roles[cells[0].split()[0].lower()] = cells[1]
    return roles


def artifacts_planes(m):
    d = Diagram('artifacts-planes', W, 900, 'Artifacts by plane',
                'Every artifact type in the registry, grouped by its primary plane: intent, coordination, system '
                'knowledge, implementation, delivery and entry, with the activities named as writers in each '
                'type reference. The engineering change record is the working record of one change.')
    d.heading('Artifacts by plane', "A plane is an artifact's role; its home is where the copy lives")
    roles = plane_roles(m)
    mx, px = 186, 594
    d.text(mx, 92, 'ARTIFACT TYPES', 13, 'mu', 'start', 700, ' letter-spacing="1.2"')
    d.text(px, 92, 'WRITTEN BY', 13, 'mu', 'start', 700, ' letter-spacing="1.2"')
    y = 104
    for plane, items in m.artifacts():
        if not items:
            continue
        writers = []
        for _, names in items:
            writers += [n for n in names if n not in writers]
        arows = flow([(label, 'sys') for label, _ in items], px - mx - 16)
        wrows = flow([(n, 'act') for n in writers], R - px - 12)
        name = plane.replace('-', ' ').capitalize()
        sub = wrap(roles.get(plane.split('-')[0], ''), 13, mx - L - 24)
        n = max(len(arows), len(wrows), 1)
        h = max(n * 34 + 20, 30 + 18 * len(sub) + 26)
        d.rect(L, y, R - L, h, 'zfill zone', stroke=1.3)
        d.text(L + 14, y + 26, name, 15, 'tx', 'start', 700)
        d.lines(L + 14, y + 46, sub, 13, 'mu', step=17)
        draw_flow(d, mx, y + 12, arows, strong=('ECR',))
        draw_flow(d, px, y + 12, wrows)
        y += h + 10
    d.text(L, y + 12, 'The ECR is the working record of one change; issues and pull requests are views of it.',
           13, 'tx')
    d.text(L, y + 32, 'Incident records and postmortems can reopen the ECR.', 13, 'rtx', 'start', 600)
    d.legend(L, y + 50, [('sys', 'artifact type'), ('act', 'activity')])
    d.h = int(y + 78)
    return d


# ----------------------------------------------------------------------------------------------
def skill_anatomy(m):
    import skill_schema
    d = Diagram('skill-anatomy', W, 700, 'Anatomy of a skill and how context loads',
                'A skill is a SKILL.md with authored metadata (kind, domain, phase, scope, invocation) and derived '
                'labels (pack, origin, role). Four kinds are in use. Context loads in three layers: descriptions '
                'always, one SKILL.md body on invocation, references only when a reading trigger applies.')
    d.heading('Anatomy of a skill', 'Metadata decides where a skill is found; layers decide what the agent reads')
    d.rect(L, 80, 380, 352, 'card', r=10)
    d.text(L + 16, 106, 'skills/<name>/SKILL.md', 15, 'tx', 'start', 700)
    d.section(L + 16, 134, 'Authored')
    kinds = m.kinds_in_use()
    authored = [('kind', ' | '.join(kinds[:2]) + ' |'), ('', ' | '.join(kinds[2:])), ('domain', 'capability area'),
                ('phase', 'a phase, or cross-phase'), ('scope', ' | '.join(sorted(skill_schema.SCOPES))),
                ('invocation', ' | '.join(sorted(skill_schema.INVOCATIONS)))]
    for i, (k, v) in enumerate(authored):
        d.text(L + 16, 160 + i * 22, k, 14, 'tx', 'start', 600)
        d.text(L + 112, 160 + i * 22, v, 13, 'mu', limit=380 - 112)
    d.section(L + 16, 312, 'Derived at build')
    derived = [('pack', 'from the plugin'), ('origin', ' | '.join(sorted(skill_schema.ORIGINS))),
               ('role', ' | '.join(sorted(skill_schema.ROLES)))]
    for i, (k, v) in enumerate(derived):
        d.text(L + 16, 338 + i * 22, k, 14, 'tx', 'start', 600)
        d.text(L + 112, 338 + i * 22, v, 13, 'mu')
    d.text(L + 16, 418, 'references/ sit beside it, read on demand', 13, 'mu')

    kx = 428
    d.section(kx, 98, 'Kind, one color each')
    about = {'system': 'shared model; not requested on its own', 'activity': 'requested work with a stopping point',
             'method': 'expertise that deepens an activity', 'workflow': 'an ordered procedure'}
    for i, kind in enumerate(kinds):
        y = 112 + i * 58
        d.box(kx, y, 116, 46, KIND_CLASS[kind], kind, size=15)
        d.lines(kx + 130, y + 28, wrap(about[kind], 13, R - kx - 130), 13, 'tx', step=17)
    y = 112 + len(kinds) * 58
    d.box(kx, y, 116, 46, 'up', 'upstream', size=15)
    d.lines(kx + 130, y + 20, ['origin, not a kind: acquired', 'and kept as published'], 13, 'tx', step=17)

    d.section(L, 470, 'How context loads')
    layers = [('Always', 'name and description of every installed skill', R - L),
              ('On invocation', 'one SKILL.md body', 520),
              ('On demand', 'references', 250)]
    for i, (name, sub, w) in enumerate(layers):
        y = 484 + i * 64
        d.rect(L, y, w, 52, 'card')
        d.text(L + 16, y + 22, name, 15, 'tx', 'start', 600)
        d.text(L + 16, y + 42, sub, 13, 'mu', limit=w - 24)
    d.text(L + 266, 484 + 2 * 64 + 22, 'only when a reading trigger applies', 13, 'tx')
    d.text(L + 266, 484 + 2 * 64 + 42, 'so small work reads little', 13, 'mu')
    d.text(L, 694, 'Selection reads descriptions, so each says when to use the skill.', 13, 'mu')
    d.h = 712
    return d


# ----------------------------------------------------------------------------------------------
def capabilities_connect(m):
    d = Diagram('capabilities-connect', W, 700, 'How capabilities connect',
                'Three relations: route, compose and hand off. Across plugins, an activity reaches expertise only '
                'by connection type. Without an installed specialist, it falls back to project evidence, general '
                'expertise and primary sources and keeps its acceptance standard.')
    d.heading('How capabilities connect', 'Three relations, and connection types across plugin boundaries')
    cw = (R - L - 28) / 3
    cards = [('Route', 'chosen by description or name'), ('Compose', 'consults expertise, keeps the outcome'),
             ('Hand off', 'ownership moves at a phase boundary')]
    for i, (title, sub) in enumerate(cards):
        x = L + i * (cw + 14)
        d.rect(x, 78, cw, 132, 'card', r=10)
        d.section(x + 14, 102, title)
        d.text(x + 14, 122, sub, 13, 'mu', limit=cw - 8)
    x0 = L + 14
    d.box(x0, 150, 92, 36, 'zone', 'request', size=14)
    d.box(x0 + 130, 150, 104, 36, 'act', 'a skill', size=14)
    d.line([(x0 + 94, 168), (x0 + 128, 168)])
    x1 = L + cw + 28
    d.box(x1, 150, 92, 36, 'act', 'activity', size=14)
    d.box(x1 + 130, 150, 104, 36, 'met', 'method', size=14)
    d.line([(x1 + 94, 160), (x1 + 128, 160)])
    d.line([(x1 + 128, 176), (x1 + 94, 176)], dash='4 3')
    x2 = L + 2 * (cw + 14) + 14
    d.box(x2, 150, 104, 36, 'act', 'activity A', size=14)
    d.box(x2 + 134, 150, 104, 36, 'act', 'activity B', size=14)
    d.line([(x2 + 106, 168), (x2 + 132, 168)], width=2.2)

    d.section(L, 246, 'Across plugins: by connection type, never by skill name')
    sources = {'Stack': 'stacks line', 'Discipline': 'discipline packs', 'Business and product': 'strategy, product methods',
               'Communication': 'documentation, visualization', 'Operations platform': 'platform packs',
               'Security and privacy': 'security methods'}
    types = m.connection_types()
    top = 262
    step = 46
    mid = top + (len(types) * step - 8) / 2
    d.box(L, mid - 40, 170, 80, 'act', 'an activity', 'e.g. ' + m.skill('design', 'activity', 'sdlc'), size=15)
    for i, kind in enumerate(types):
        y = top + i * step
        d.box(270, y, 210, 38, 'zone', kind, size=14)
        d.line([(L + 172, mid), (268, y + 19)], width=1.2)
        d.line([(482, y + 19), (512, y + 19)], dash='4 3', width=1.3)
        d.text(518, y + 24, sources[kind] + ', if installed', 13, 'mu', limit=R - 518)
    fy = top + len(types) * step + 22
    d.line([(L + 85, mid + 42), (L + 85, fy - 2)], dash='5 4', width=1.8)
    d.text(L + 95, fy - 14, 'nothing installed?', 13, 'tx', 'start', 600)
    d.rect(L, fy, R - L, 72, 'host')
    d.text(L + 18, fy + 28, 'Fallback: project evidence, general expertise and primary sources', 15, 'tx', 'start', 600)
    d.text(L + 18, fy + 52, 'The acceptance standard stays. Missing guidance is reported apart from a missing tool.',
           13, 'mu')
    d.legend(L, fy + 98, [('act', 'activity'), ('met', 'method'), ('zone', 'connection type'),
                          ('host', 'fallback')])
    d.h = fy + 126
    return d


# ----------------------------------------------------------------------------------------------
def factory_fit(m):
    d = Diagram('factory-fit', W, 820, 'One ticket through a software factory',
                'A ticket moves through eight steps across three lanes: your product team, Conditor and your '
                'factory software. People file the ticket, answer decision requests and approve the exact commit. '
                'Conditor decides readiness, does the work within scope and shapes the return record. The factory '
                'software leases the work order, isolates the run, runs the independent review, releases and '
                'records telemetry.')
    d.heading('One ticket through a software factory', 'Follow the numbers; each step sits in the lane that does it')
    lanes = [('Your product team', 'card', L, 262), ('Conditor', 'zact', L + 280, 262),
             ('Your factory software', 'host', L + 560, R - L - 560)]
    top, step, bh = 80, 62, 46
    bottom = top + 48 + 7 * step + bh + 18
    for name, cls, x, w in lanes:
        d.rect(x, top, w, bottom - top, cls if cls != 'card' else 'zfill zone', r=10, stroke=1.6)
        d.text(x + w / 2, top + 28, name, 15, 'tx', 'middle', 700)
    intake = m.skill('intake', 'activity', 'sdlc')
    steps = [(0, 'Ticket filed', 'by a person or a system'),
             (1, intake, 'ready, or back with a reason'),
             (2, 'Work order leased', 'to one agent'),
             (1, 'The activity runs', 'in scope, to its stopping point'),
             (1, 'Return record', 'result, evidence, open questions'),
             (2, 'Independent review', 'findings in an evidence block'),
             (0, 'Approval', 'of the exact commit'),
             (2, 'Release and telemetry', "under the host's controls")]
    pos = []
    for n, (lane, title, sub) in enumerate(steps):
        _, _, lx, lw = lanes[lane]
        x, y = lx + 18, top + 48 + n * step
        cls = {0: 'card', 1: 'act', 2: 'host'}[lane]
        d.box(x, y, lw - 36, bh, cls, title, sub, size=14)
        badge(d, x, y, n + 1)
        pos.append((x, y, lw - 36))
    for n in range(7):
        (xa, ya, wa), (xb, yb, wb) = pos[n], pos[n + 1]
        if xa == xb:
            d.line([(xa + wa / 2, ya + bh + 1), (xb + wb / 2, yb - 3)], width=1.8)
        else:
            sx = xa + wa + 1 if xb > xa else xa - 1
            d.line([(sx, ya + bh / 2), (xb + wb / 2, ya + bh / 2), (xb + wb / 2, yb - 3)], width=1.8)
    # step 4 side boxes
    x4, y4, w4 = pos[3]
    sx, sw = lanes[2][2] + 18, lanes[2][3] - 36
    d.box(sx, y4, sw, bh, 'host', 'Isolated workspace', 'scoped credentials', size=14)
    d.line([(x4 + w4 + 2, y4 + bh / 2), (sx - 2, y4 + bh / 2)], start=True, width=1.4)
    px, pw = lanes[0][2] + 18, lanes[0][3] - 36
    d.rect(px, y4, pw, bh, 'card', extra=' stroke-dasharray="4 3"')
    d.text(px + pw / 2, y4 + 19, 'Decision request', 14, 'tx', 'middle', 600)
    d.text(px + pw / 2, y4 + 37, 'only a person can answer', 13, 'mu', 'middle')
    d.line([(px + pw + 2, y4 + bh / 2), (x4 - 2, y4 + bh / 2)], dash='4 3', start=True, width=1.4)

    y = bottom + 34
    d.section(L, y, 'The forms they exchange: ports')
    forms = [('Work order', 'what to do, scope, stopping point', 'step 3'),
             ('Return record', 'what was done, with evidence', 'step 5'),
             ('Decision request', 'a question for a person', 'step 4')]
    fw = (R - L - 28) / 3
    for i, (title, sub, when) in enumerate(forms):
        x = L + i * (fw + 14)
        d.rect(x, y + 14, fw, 72, 'sys')
        d.text(x + 14, y + 38, title, 15, 'tx', 'start', 700)
        d.text(x + 14, y + 58, sub, 13, 'tx', limit=fw - 20)
        d.text(x + 14, y + 76, when, 13, 'mu')
    d.lines(L, y + 120, wrap('Conditor defines the work and the forms; your software runs the agents and enforces '
                             'the controls.', 14, R - L, 700), 14, 'tx', 'start', 700, step=19)
    d.legend(L, y + 154, [('->', 'next step'), ('-->', 'question and answer')])
    d.h = y + 182
    return d


# ----------------------------------------------------------------------------------------------
def repo_map(m):
    d = Diagram('repo-map', W, 640, 'Map of the repository',
                'Maintainers edit sources under plugins, the depot manifest and lock, docs, evals, scripts and '
                'tests. Upstream snapshots are immutable inputs. The offline builder writes bundles to a new '
                'destination; CI publishes them to the claude-marketplace branch. Checks confirm structure, not '
                'agent behavior.')
    d.heading('Where things live', 'Edit the owning source; never edit build output by hand')
    d.section(L, 94, 'Sources: edit here')
    d.rect(L, 106, 370, 356, 'zfill zone', r=12)
    d.rect(L + 16, 120, 338, 120, 'card')
    d.text(L + 30, 144, 'plugins/<bundle>/', 15, 'tx', 'start', 700)
    for i, (a, b) in enumerate([('plugin.json', 'manifest'), ('skills/<name>/', 'SKILL.md, references'),
                                ('README, notices', 'package framing')]):
        d.text(L + 30, 170 + i * 22, a, 13, 'tx', 'start', 600)
        d.text(L + 186, 170 + i * 22, b, 13, 'mu')
    d.box(L + 16, 252, 338, 56, 'up', 'upstream snapshots', 'immutable; adapted only in output', size=14)
    d.box(L + 16, 320, 338, 56, 'card', 'agent-depot.json and lock', 'pins and snapshot identities', size=14)
    d.box(L + 16, 388, 338, 60, 'card', 'docs/, evals/, scripts/, tests/', 'guides, eval cases, builder, checks', size=14)

    d.box(420, 244, 100, 76, 'wf', 'build', 'offline', size=16)
    d.line([(L + 372, 282), (418, 282)], width=2.2)
    d.line([(522, 282), (552, 282)], width=2.2)

    d.section(556, 94, 'Generated: never edit')
    d.rect(556, 106, R - 556, 356, 'gen', r=12)
    gen = [('bundles', 'one per plugin, new destination'), ('claude-marketplace branch', 'published by CI'),
           ('root marketplace catalog', 'from the manifests'), ('docs inventories', 'skill map, graph, diagrams')]
    for i, (a, b) in enumerate(gen):
        d.box(572, 122 + i * 84, R - 572 - 16, 68, 'gen', a, b, size=14)

    y = 500
    d.section(L, y, 'Checks: structure, not agent behavior')
    checks = [('validate_plugins', 'manifests, pins'), ('check_collection', 'links, names'),
              ('unittest', 'regressions'), ('--check scripts', 'generated files'), ('evals', 'lint, grader test')]
    cw = (R - L - 4 * 10) / 5
    for i, (a, b) in enumerate(checks):
        d.box(L + i * (cw + 10), y + 14, cw, 56, 'card', a, b, size=14)
    d.legend(L, y + 96, [('card', 'source'), ('up', 'upstream input'), ('wf', 'builder'), ('gen', 'generated')])
    d.h = y + 124
    return d


# ----------------------------------------------------------------------------------------------
def strategy_cycle(m):
    d = Diagram('strategy-cycle', W, 520, 'The strategy cycle',
                'The strategy plugin\'s four phases as a loop, each listing the strategy activities whose metadata '
                'places them there: understand, choose, commit and review. Review evidence reopens understand or '
                'choose. The roadmap bets accepted in commit hand off, dashed, to product definition in the sdlc '
                'plugin, reached by capability.')
    d.heading('The strategy cycle', 'Understand, choose, commit, review; evidence reopens earlier choices')
    questions = {'understand': 'What is true about customers, market and idea?',
                 'choose': 'Where to play, how to win, how to capture value',
                 'commit': 'The bets, numbers, channels and capital for the period',
                 'review': 'Does the strategy still hold?'}
    bw, gap_x, gap_y, top = 262, 52, 74, 84
    inner = bw - 28
    cells = {}
    for phase in STRATEGY_PHASES:
        q = wrap(questions[phase], 13, inner)
        rows = flow([(a, 'act') for a in m.strategy_activities(phase)], inner)
        cells[phase] = (q, rows, 58 + 17 * len(q) + len(rows) * 34)
    row_h = [max(cells['understand'][2], cells['choose'][2]), max(cells['commit'][2], cells['review'][2])]
    # loop order: understand (top left) -> choose (top right) -> commit (bottom right) -> review (bottom left)
    xs = {'understand': L, 'choose': L + bw + gap_x, 'commit': L + bw + gap_x, 'review': L}
    ys = {'understand': top, 'choose': top, 'commit': top + row_h[0] + gap_y, 'review': top + row_h[0] + gap_y}
    hs = {'understand': row_h[0], 'choose': row_h[0], 'commit': cells['commit'][2], 'review': cells['review'][2]}
    for i, phase in enumerate(STRATEGY_PHASES):
        x, y, h = xs[phase], ys[phase], hs[phase]
        q, rows, _ = cells[phase]
        d.rect(x, y, bw, h, 'zfill zone')
        badge(d, x + 2, y + 2, i + 1)
        d.text(x + 20, y + 28, phase.capitalize(), 15, 'tx', 'start', 700)
        d.lines(x + 20, y + 48, q, 13, 'mu', step=17, limit=inner)
        draw_flow(d, x + 14, y + 46 + 17 * len(q), rows)

    ux, cx_, kx, rx_ = (xs[p] for p in STRATEGY_PHASES)
    uy, cy_, ky, ry_ = (ys[p] for p in STRATEGY_PHASES)
    mid0 = top + 40
    d.line([(ux + bw + 2, mid0), (cx_ - 4, mid0)], width=2)                          # understand -> choose
    d.line([(cx_ + bw / 2, cy_ + hs['choose'] + 2), (kx + bw / 2, ky - 4)], width=2)  # choose -> commit
    mid1 = ky + 40
    d.line([(kx - 2, mid1), (rx_ + bw + 4, mid1)], width=2)                           # commit -> review
    # review evidence reopens understand and choose
    gap_top, gap_bottom = uy + hs['understand'], ry_
    vx = ux + 70
    d.line([(vx, gap_bottom - 2), (vx, gap_top + 4)], 'rf', dash='5 4', width=1.8)
    d.line([(ux + bw - 40, gap_bottom - 2), (cx_ + 40, gap_top + 4)], 'rf', dash='5 4', width=1.8)
    d.text(vx + 12, (gap_top + gap_bottom) / 2 + 5, 'evidence reopens', 13, 'rtx', 'start', 600)

    # handoff to product definition in sdlc
    hx = kx + bw + 104
    hw = R - hx
    sdlc = m.plugin('sdlc')
    d.rect(hx, ky + 10, hw, 76, 'host', r=8)
    d.text(hx + hw / 2, ky + 38, sdlc, 15, 'tx', 'middle', 700, limit=hw - 12)
    d.text(hx + hw / 2, ky + 58, 'product definition', 13, 'mu', 'middle', limit=hw - 12)
    d.text(hx + hw / 2, ky + 75, 'by capability', 13, 'mu', 'middle', limit=hw - 12)
    d.line([(kx + bw + 2, ky + 66), (hx - 4, ky + 66)], dash='5 4', width=1.8)
    d.lines((kx + bw + hx) / 2, ky + 34, ['accepted', 'roadmap bets'], 13, 'tx', 'middle', 600, step=17,
            limit=hx - kx - bw - 8)

    end = max(ky + hs['commit'], ry_ + hs['review'])
    d.text(L, end + 32, 'Phases come from each strategy skill\'s metadata. They name outcomes, not a compulsory order.',
           13, 'tx')
    d.legend(L, end + 52, [('zfill zone', 'phase'), ('act', 'activity'), ('->', 'next'), ('red--', 'reopens'),
                           ('-->', 'handoff'), ('host', 'other plugin')])
    d.h = int(end + 80)
    return d


FIGURES = {
    'conditor-overview': conditor_overview,
    'lifecycle-intake': lifecycle_intake,
    'lifecycle-cycle': lifecycle_cycle,
    'lifecycle-threads': lifecycle_threads,
    'strategy-cycle': strategy_cycle,
    'starting-situations': starting_situations,
    'roles-lifecycle': roles_lifecycle,
    'artifacts-planes': artifacts_planes,
    'skill-anatomy': skill_anatomy,
    'capabilities-connect': capabilities_connect,
    'factory-fit': factory_fit,
    'repo-map': repo_map,
}

RETIRED = re.compile(r'(?<![\w-])(refine|develop|write-spec|code-review|guide-[a-z-]+|design-system|'
                     r'design-security|staff)(?![\w-])', re.I)
