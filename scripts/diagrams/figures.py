"""The documentation diagrams: one function per image in docs/images/.

Layout and prose labels are written here. Skill names, kinds, phases, counts,
artifact types and the role matrix come from `model.Model`, so they follow the
metadata. Every canvas is 880 wide, GitHub's content width, and no text is
smaller than 13px.
"""
import json
import math
import re

from model import PHASES, ROLES, ROOT, STRATEGY_PHASES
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
    deliver = m.skill('deliver', 'workflow', 'sdlc')
    d.lines(L, y + 146, wrap(f'In a factory, the factory software takes the place of the {deliver} workflow: it '
                             f'queues the tickets and runs each one.', 13, R - L), 13, 'mu', step=18)
    d.legend(L, y + 178, [('->', 'next step'), ('-->', 'question and answer')])
    d.h = y + 206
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
           ('root marketplace catalog', 'from the manifests'), ('docs tables and diagrams', 'reference tables, SVG diagrams')]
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


# ----------------------------------------------------------------------------------------------
def arc_path(cx, cy, r, a1, a2, clockwise=True):
    """SVG arc from angle a1 to a2 (degrees, 0 = east, clockwise positive)."""
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    x2, y2 = cx + r * math.cos(math.radians(a2)), cy + r * math.sin(math.radians(a2))
    span = (a2 - a1) % 360 if clockwise else (a1 - a2) % 360
    return (f'M{x1:.1f} {y1:.1f}A{r:g} {r:g} 0 {1 if span > 180 else 0} {1 if clockwise else 0} '
            f'{x2:.1f} {y2:.1f}')


def phase_activities_in_routes(m, data, phase):
    """sdlc activities whose metadata places them in `phase` and that a route or signal uses."""
    used = {s['activity'] for w in data['work_types'] for s, _ in steps_of(w)}
    used |= {n for s in data['signals'] for n in s['processed_by']}
    return [a for a in m.phase_activities(phase) if a in used]


def steps_of(work_type):
    for item in work_type['route']:
        if 'for_each' in item:
            for step in item['steps']:
                yield step, item['for_each']
        else:
            yield item, None


def work_type_cycle(m):
    data = m.work_types()
    types = data['work_types']
    d = Diagram('work-type-cycle', W, 1000, 'The lifecycle as a cycle, with each work type\'s route',
                'The seven SDLC phases form a ring, each labelled with its activities and the documents it writes. '
                'Intake sits in the center as the front door for every request. Each of the eight work types is a '
                'colored ring: a filled stop runs a phase fully, a hollow stop checks it and records the result, and '
                'a phase the ring passes without a stop is skipped. Dashed arrows return work to planning: an '
                'epic loops back to plan for each milestone, a spike returns new work items to intake, and an '
                'hotfix and an incident return to intake for the backfilled record and follow-ups. Signals '
                'from operation enter at maintenance.')
    d.heading('Work types and their routes', 'The cycle of phases, with each work type as a ring of stops')
    cx, cy = 440, 452
    zone, outer, step = 250, 236, 18
    radii = [outer - i * step for i in range(len(types))]
    n = len(PHASES)
    angle = [-90 + i * 360 / n for i in range(n)]

    d.raw(f'<circle cx="{cx}" cy="{cy}" r="{zone}" class="zfill zone" stroke-width="1.4"/>')
    for a in angle:
        b = math.radians(a - 180 / n)
        d.raw(f'<line x1="{cx + 84 * math.cos(b):.1f}" y1="{cy + 84 * math.sin(b):.1f}" '
              f'x2="{cx + zone * math.cos(b):.1f}" y2="{cy + zone * math.sin(b):.1f}" class="ln" '
              f'stroke-width="1" opacity="0.5"/>')

    # markers for the dashed returns, one per work-type color
    d.raw('<defs>' + ''.join(
        f'<marker id="work-type-cycle-m{k}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" '
        f'markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" class="w{k}f"/></marker>'
        for k in range(len(types))) + '</defs>')

    for k, work_type in enumerate(types):
        r = radii[k]
        depth = m.depth(work_type)
        stops = [i for i, phase in enumerate(PHASES) if depth[phase]]
        a1, a2 = angle[stops[0]], angle[stops[-1]]
        if len(stops) > 1:
            d.raw(f'<path d="{arc_path(cx, cy, r, a1, a2)}" class="w{k}" fill="none" stroke-width="5" '
                  f'stroke-linecap="round"/>')
        if work_type.get('returns_to'):
            target = angle[PHASES.index(m.route_phase({'activity': work_type['returns_to']['activity']}))]
            back = (a2 - target) % 360 <= (target - a2) % 360
            rr = r - 9
            start = a2 - 5 if back else a2 + 5
            end = target + 6 if back else target - 6
            d.raw(f'<path d="{arc_path(cx, cy, rr, start, end, clockwise=not back)}" class="w{k}" fill="none" '
                  f'stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#work-type-cycle-m{k})"/>')
        for i in stops:
            x, y = cx + r * math.cos(math.radians(angle[i])), cy + r * math.sin(math.radians(angle[i]))
            if depth[PHASES[i]] == 'full':
                d.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" class="w{k}f zs" stroke-width="2.5"/>')
            else:
                d.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" class="zfill w{k}" stroke-width="3"/>')

    # phase labels outside the ring
    label_r = zone + 16
    for i, phase in enumerate(PHASES):
        a = math.radians(angle[i])
        c, s = math.cos(a), math.sin(a)
        x, y = cx + label_r * c, cy + label_r * s
        anchor = 'middle' if abs(c) < 0.3 else ('start' if c > 0 else 'end')
        if phase == 'maintenance':
            maintenance = m.select('sdlc', 'activity', 'maintenance')
            if not maintenance or not all(n.startswith('run-') for n in maintenance):
                raise ValueError('maintenance label no longer matches the maintenance activities')
            acts = 'run-* reviews and maintenance'
        else:
            acts = ', '.join(phase_activities_in_routes(m, data, phase))
        width = 300 if anchor == 'middle' else (R - x if anchor == 'start' else x - L)
        width = min(width, 300 if anchor == 'middle' else 230)
        writes = wrap(data['phases'][phase]['writes'], 13, width)
        acts_lines = wrap(acts, 13, width, 600)
        block = 19 + 17 * (len(acts_lines) + len(writes))
        if s < -0.9:
            top = y - block - 4
        elif s > 0.5:
            top = y + 6
        else:
            top = y - block / 2 + 4
        d.text(x, top + 15, phase.capitalize(), 15, 'tx', anchor, 700, limit=width)
        yy = d.lines(x, top + 34, acts_lines, 13, 'tx', anchor, 600, step=17, limit=width)
        d.lines(x, yy, writes, 13, 'mu', anchor, step=17, limit=width)

    # signals entering at maintenance
    a = math.radians(-121)
    x1, y1 = cx + (zone + 62) * math.cos(a), cy + (zone + 62) * math.sin(a)
    x2, y2 = cx + (zone + 4) * math.cos(a), cy + (zone + 4) * math.sin(a)
    d.line([(x1, y1), (x2, y2)], width=2)
    d.text(x1 - 4, y1 - 40, 'signals from operation', 13, 'tx', 'end', 700)
    d.lines(x1 - 4, y1 - 22, ['monitoring, support,', 'advisories, analytics'], 13, 'mu', 'end', step=16)

    # intake in the center
    intake = m.skill('intake', 'activity', 'sdlc')
    d.raw(f'<circle cx="{cx}" cy="{cy}" r="76" class="act" stroke-width="1.6"/>')
    d.text(cx, cy - 14, intake, 17, 'tx', 'middle', 700)
    d.lines(cx, cy + 8, ['front door for', 'every request'], 13, 'tx', 'middle', step=17)

    # legend: one row per work type
    y = cy + zone + 112
    d.section(L, y, 'Work types')
    col = (R - L) / 2
    summaries = [wrap(w['summary'], 13, col - 40) for w in types]
    y0 = y + 20
    for row in range(math.ceil(len(types) / 2)):
        pair = range(2 * row, min(2 * row + 2, len(types)))
        for k in pair:
            x0 = L + (k % 2) * col
            d.rect(x0, y0 + 4, 22, 6, f'w{k}f', r=3, stroke=0)
            d.text(x0 + 30, y0 + 12, types[k]['name'], 14, 'tx', 'start', 700)
            d.lines(x0 + 30, y0 + 31, summaries[k], 13, 'mu', step=17, limit=col - 40)
        y0 += 46 + 17 * (max(len(summaries[k]) for k in pair) - 1)
    y = y0 + 6
    x = L
    d.raw(f'<circle cx="{x + 7}" cy="{y + 6}" r="6.5" class="lnf"/>')
    d.text(x + 20, y + 11, 'runs the phase fully', 13, 'mu')
    x += 20 + text_width('runs the phase fully', 13) + 24
    d.raw(f'<circle cx="{x + 7}" cy="{y + 6}" r="5.5" class="bg ln" stroke-width="2.5"/>')
    d.text(x + 20, y + 11, 'checks it and records the result', 13, 'mu')
    x += 20 + text_width('checks it and records the result', 13) + 24
    d.line([(x, y + 6), (x + 28, y + 6)], dash='5 4')
    d.text(x + 34, y + 11, 'returns to planning', 13, 'mu')
    d.text(L, y + 36, 'A ring that passes a phase without a stop skips it. Read clockwise from planning.', 13, 'mu')
    d.h = int(y + 52)
    return d


# Static versions of the scenario explorer. Each step is (lane, label, output); a label that names a
# skill is checked against its metadata and the work types' routes.
LANES = ('strategy',) + PHASES
SCENARIOS = {
    'scenario-new-application': (
        'New application', ('epic', 'feature'),
        'Strategy hands an epic to intake; define and plan set the scope and milestones; each milestone is '
        'analyzed, designed and cut into tickets. deliver runs each ticket in its own worktree, in parallel where '
        'tickets do not collide: a light check that the requirements and design it cites still hold, then implement '
        'and test. The milestone is reviewed once and released with your go-ahead.',
        [('strategy', 'strategy', 'roadmap bet'), ('planning', 'intake', 'epic, build mode'),
         ('planning', 'define', 'PRD'), ('planning', 'plan', 'rough milestones'),
         ('requirements', 'analyze', 'SRS for the milestone'), ('design', 'design', 'SDD, API spec, ADRs, evidence'),
         ('planning', 'plan', 'readiness, tickets, step table'), ('planning', 'deliver', 'first batch, asks you'),
         ('planning', 'intake', 'light: ready check'), ('requirements', 'analyze', 'light: cited SRS IDs hold'),
         ('design', 'design', 'light: cited sections hold'), ('implementation', 'implement', 'own worktree'),
         ('testing', 'test', 'CI; grader if R2–R3'),
         ('implementation', 'review', 'whole milestone, once'), ('deployment', 'release', 'you run /release'),
         ('maintenance', 'operate', 'signals back to intake')],
        [(4, 6, 'each milestone'), (7, 12, 'deliver: per ticket')]),
    'scenario-large-feature': (
        'Large feature on an existing product', ('epic', 'feature'),
        'An epic in change mode. Define writes the feature PRD; analyze and design edit the standing documents in '
        'place under one feature-level ECR; plan cuts tickets and deliver runs each with light checks, then implement and test; the '
        'milestone is reviewed once before release.',
        [('planning', 'intake', 'epic, change mode'), ('planning', 'define', 'feature PRD'),
         ('planning', 'plan', 'rough milestones'), ('requirements', 'analyze', 'SRS edits, feature ECR'),
         ('design', 'design', 'SDD edits, ADR'), ('planning', 'plan', 'readiness, tickets'),
         ('planning', 'deliver', 'first batch, asks you'), ('planning', 'intake', 'light: ready check'),
         ('requirements', 'analyze', 'light: cited SRS IDs hold'), ('design', 'design', 'light: cited sections hold'),
         ('implementation', 'implement', 'PR per ticket'),
         ('testing', 'test', 'CI; grader if R2–R3'), ('implementation', 'review', 'whole milestone, once'),
         ('deployment', 'release', 'release note')],
        [(6, 11, 'deliver: per ticket')]),
    'scenario-feature': (
        'Feature', ('feature',),
        'A feature small enough for one ticket: no define or plan. Analysis and design are recorded in its ECR '
        'and edit the SRS and SDD in place, in the same pull request as the code.',
        [('planning', 'intake', 'feature, change mode, R1'), ('requirements', 'analyze', 'SRS edit, ECR'),
         ('design', 'design', 'SDD edit, ECR design'), ('implementation', 'implement', 'PR'),
         ('testing', 'test', 'test evidence'), ('implementation', 'review', 'findings'),
         ('deployment', 'release', 'release note')], []),
    'scenario-bug': (
        'Bug from a customer', ('bug',),
        'A support report becomes a bug. Analysis reproduces it and names the violated requirement; design '
        'usually records no impact; the fix ships with a regression test. No plan is involved.',
        [('maintenance', 'support report', 'signal'), ('planning', 'intake', 'bug, R1'),
         ('requirements', 'analyze', 'light: reproduction, REQ'), ('design', 'design', 'light: no design impact'),
         ('implementation', 'fix', 'repair, regression test'), ('testing', 'test', 'test evidence'),
         ('implementation', 'review', 'findings'), ('deployment', 'release', 'release note')], []),
    'scenario-incident': (
        'Incident', ('incident', 'hotfix'),
        'Monitoring raises an incident. Service is restored first, with a hotfix; the postmortem then '
        'sends the backfilled record and its follow-ups through intake.',
        [('maintenance', 'alert', 'signal'), ('maintenance', 'run-incident-response', 'incident record'),
         ('implementation', 'fix', 'hotfix issue and PR'), ('testing', 'test', 'smoke tests'),
         ('implementation', 'review', 'expedited review'), ('deployment', 'release', 'hotfix release'), ('maintenance', 'run-postmortem', 'postmortem'),
         ('planning', 'intake', 'backfilled ECR, follow-ups')], []),
    'scenario-security-advisory': (
        'Security advisory', ('chore',),
        'A scanner flags a vulnerable dependency. Security maintenance assesses exposure; a routine upgrade is a '
        'chore with no ECR, and an exploited one would be a hotfix.',
        [('maintenance', 'advisory', 'signal'), ('maintenance', 'run-security-maintenance', 'exposure assessment'),
         ('planning', 'intake', 'chore, R0'), ('implementation', 'implement', 'upgrade PR'),
         ('testing', 'test', 'test evidence'), ('implementation', 'review', 'approval'),
         ('deployment', 'release', 'release note')], []),
    'scenario-product-insight': (
        'Product insight', ('improvement',),
        'Analytics show users dropping off. Feedback analysis turns the signal into an improvement; a light analysis '
        'sets the quality goal, design edits the UX spec and SDD, and the improvement ships like any change.',
        [('maintenance', 'analytics', 'signal'), ('maintenance', 'run-product-feedback-analysis', 'insight'),
         ('planning', 'intake', 'improvement, R1'), ('requirements', 'analyze', 'light: quality goal'),
         ('design', 'design', 'UX spec and SDD edits'), ('implementation', 'implement', 'PR'),
         ('testing', 'test', 'test evidence'), ('implementation', 'review', 'findings'),
         ('deployment', 'release', 'release note')], []),
    'scenario-spike': (
        'Spike', ('spike',),
        'A question that needs research or a decision before the work can be sized. The spike always ends '
        'with a research report, an ADR and new work items for intake, without being asked; nothing ships.',
        [('planning', 'intake', 'spike issue, question, time box'), ('requirements', 'analyze', 'light: question, options, sources'),
         ('design', 'design', 'research report and ADR'), ('planning', 'intake', 'new work items')], []),
}


def check_scenario(m, data, name, type_ids, steps):
    """Each named activity sits in the lane its route or metadata gives it, and belongs to a route or signal."""
    by_id = {w['id']: w for w in data['work_types']}
    route_phases, allowed = {}, set()
    for type_id in type_ids:
        work_type = by_id[type_id]
        for step, _ in steps_of(work_type):
            route_phases.setdefault(step['activity'], set()).add(m.route_phase(step))
            allowed.add(step['activity'])
        if work_type.get('returns_to'):
            allowed.add(work_type['returns_to']['activity'])
    signals = {n for s in data['signals'] for n in s['processed_by']}
    # A workflow is drawn only where the route data names it, such as deliver in the epic's return.
    named = ' '.join(by_id[t].get('returns_to', {}).get('with', '') for t in type_ids)
    for lane, label, _ in steps:
        if label in m.skills and m.skills[label]['kind'] == 'workflow':
            if f'`{label}`' not in named:
                raise ValueError(f'{name}: the {"/".join(type_ids)} route data does not name the {label} workflow')
            m.skill(label, 'workflow', 'sdlc')
        elif label in m.skills:
            row = m.skills[label]
            if row['plugin'] != 'sdlc' or label not in allowed | signals:
                raise ValueError(f'{name}: {label} is not on the {"/".join(type_ids)} route or a signal path')
            phases = route_phases.get(label) or {row['phase']}
            if lane not in phases:
                raise ValueError(f'{name}: {label} drawn in {lane}, but its route puts it in {sorted(phases)}')
            m.skill(label)
        elif lane not in ('strategy', 'maintenance'):
            raise ValueError(f'{name}: {label!r} is neither a skill nor a signal in the strategy or maintenance lane')


def scenario(m, name):
    data = m.work_types()
    title, type_ids, note, steps, groups = SCENARIOS[name]
    check_scenario(m, data, name, type_ids, steps)
    color = [w['id'] for w in data['work_types']].index(type_ids[0])
    names = ', '.join(by['name'].lower() for by in data['work_types'] if by['id'] in type_ids)
    d = Diagram(name, W, 800, f'Scenario: {title}',
                f'{note} Lanes are strategy and the seven SDLC phases; the numbered path runs left to right '
                f'through the lanes in which each step works: ' + ', then '.join(label for _, label, _ in steps)
                + '.')
    d.heading(title, f'Work type: {names}')
    lw, top, rh = 132, 80, 40
    n = len(steps)
    cw = (R - L - lw) / n
    for i, lane in enumerate(LANES):
        y = top + i * rh
        if i % 2 == 0:
            d.rect(L, y, R - L, rh, 'zfill', r=0, stroke=0)
        d.text(L + 10, y + rh / 2 + 5, lane.capitalize(), 14, 'tx', 'start', 600)
    bottom = top + len(LANES) * rh

    def X(k):
        return L + lw + k * cw + cw / 2

    def Y(lane):
        return top + LANES.index(lane) * rh + rh / 2

    for gi, (a, b, label) in enumerate(groups):
        x1, x2 = L + lw + a * cw + 3, L + lw + (b + 1) * cw - 3
        y1, y2 = top + 3 + gi * 5, bottom - 3 - gi * 5
        d.raw(f'<rect x="{x1:.1f}" y="{y1:.1f}" width="{x2 - x1:.1f}" height="{y2 - y1:.1f}" rx="8" '
              f'class="w{color}" fill="none" stroke-width="1.5" stroke-dasharray="6 5"/>')
        d.text(x1 + 6, y1 + 16, label, 13, f'w{color}f', 'start', 700)
    if groups:
        # faint copies of the innermost group's path: the same steps run for several items at once
        a, b, _ = groups[-1]
        for offset in (7, 14):
            ghost = ' L'.join(f'{X(k) + offset:.1f} {Y(steps[k][0]) + offset * 0.4:.1f}' for k in range(a, b + 1))
            d.raw(f'<path d="M{ghost}" class="w{color}" fill="none" stroke-width="2" opacity="0.35"/>')
    points = ' L'.join(f'{X(k):.1f} {Y(lane):.1f}' for k, (lane, _, _) in enumerate(steps))
    d.raw(f'<path d="M{points}" class="w{color}" fill="none" stroke-width="3.5" stroke-linejoin="round"/>')
    for k, (lane, label, output) in enumerate(steps):
        x, y = X(k), Y(lane)
        if output.startswith('light'):
            # a light check confirms and records, drawn hollow as in the work-type cycle
            d.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" class="bg w{color}" stroke-width="2.5"/>')
            d.text(x, y + 4.5, str(k + 1), 13, f'w{color}f', 'middle', 700)
        else:
            d.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" class="w{color}f"/>')
            d.text(x, y + 4.5, str(k + 1), 13, 'bg', 'middle', 700)
    # numbered steps below the lanes, in two columns
    y = bottom + 30
    half = math.ceil(n / 2)
    colw = (R - L) / 2
    for column in range(2):
        rows = list(enumerate(steps))[column * half:(column + 1) * half]
        if not rows:
            continue
        x0 = L + column * colw
        name_w = max(text_width(label, 13, 700) for _, (_, label, _) in rows) + 12
        for k, (lane, label, output) in rows:
            y0 = y + (k - column * half) * 22
            d.text(x0 + 10, y0, f'{k + 1}', 13, 'mu', 'middle', 700)
            d.text(x0 + 26, y0, label, 13, 'tx', 'start', 700)
            d.text(x0 + 26 + name_w, y0, output, 13, 'mu', limit=colw - 36 - name_w)
    y += half * 22
    if any(output.startswith('light') for _, _, output in steps):
        y += 8
        d.raw(f'<circle cx="{L + 8}" cy="{y - 4}" r="7" class="w{color}f"/>')
        d.text(L + 22, y + 1, 'runs the phase fully', 13, 'mu')
        x = L + 22 + text_width('runs the phase fully', 13) + 22
        d.raw(f'<circle cx="{x + 8}" cy="{y - 4}" r="6" class="bg w{color}" stroke-width="2.5"/>')
        d.text(x + 22, y + 1, 'light check: confirms and records', 13, 'mu')
        y += 22
    d.lines(L, y + 6, wrap(note, 13, R - L), 13, 'mu', step=18)
    d.h = int(y + 6 + 18 * len(wrap(note, 13, R - L)) + 4)
    return d


# ----------------------------------------------------------------------------------------------
# The README heroes: what Conditor adds, and the lifecycle condensed to four example work types.
def ask_stop(d, x, y, r=9):
    """The '?' stop where the agent shows what it wrote and asks before going on."""
    d.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="ask" stroke-width="1.2"/>')
    d.text(x, y + 4.5, '?', 13, 'askt', 'middle', 800)


def tick(d, x, y, r=8):
    d.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="okf"/>')
    d.raw(f'<path d="M{x - 4:.1f} {y:.1f}l3 3l5 -6" fill="none" class="halo" stroke-width="2"/>')


def code_icon(d, x, y, label, cls, ask=False):
    d.rect(x, y, 34, 42, cls, r=4, stroke=1.6)
    d.text(x + 17, y + 27, '</>', 13, 'mu', 'middle', 700)
    d.text(x + 17, y + 60, label, 13, 'tx', 'middle', 600)
    if ask:
        ask_stop(d, x + 34, y + 4)


def doc_icon(d, x, y, label):
    w, h = 34, 42
    d.raw(f'<path d="M{x} {y}h{w - 10}l10 10v{h - 10}h-{w}z" class="iconok" stroke-width="1.6"/>')
    d.raw(f'<path d="M{x + w - 10} {y}v10h10" fill="none" class="iconok" stroke-width="1.4"/>')
    for k in range(3):
        d.raw(f'<line x1="{x + 7}" y1="{y + 18 + k * 7}" x2="{x + w - 8 - (k % 2) * 6}" y2="{y + 18 + k * 7}" '
              f'class="ok" stroke-width="1.6"/>')
    d.text(x + w / 2, y + h + 18, label, 13, 'tx', 'middle', 600)


def proof_icon(d, x, y, label):
    d.raw(f'<circle cx="{x + 17}" cy="{y + 21}" r="19" class="iconok" stroke-width="1.8"/>')
    d.raw(f'<path d="M{x + 8} {y + 21}l6 6l12 -13" fill="none" class="ok" stroke-width="2.6"/>')
    d.text(x + 17, y + 60, label, 13, 'tx', 'middle', 600)


def conditor_contrast(m):
    d = Diagram('conditor-contrast', W, 366, 'Same model, same harness: Conditor adds the method',
                'Two rows compare a coding agent alone with the same agent and Conditor. Alone, the process is '
                'improvised and skips steps; you are left with code and open questions about why it changed and '
                'what else it touched, so you re-check everything yourself or hope. With Conditor, the agent '
                'follows the same proven route every time and stops to ask at set points; you are left with the '
                'code, the why and the proof: tested, independently reviewed and waiting for your go-ahead to '
                'merge, with evidence on every change.')
    d.text(20, 26, 'Same model. Same harness. Conditor adds the method.', 16, 'tx', 'start', 700)
    for x, label in ((150, 'The process'), (450, "What you're left with"), (670, 'Can you trust it?')):
        d.text(x, 62, label, 13.5, 'mu', 'start', 700)
    y1, y2, rh = 76, 220, 132
    stops = [160 + k * 46 for k in range(6)]

    # agent alone: an improvised path that wobbles, skips stops and doubles back
    d.rect(20, y1, 840, rh, 'rbg', r=12, stroke=0)
    d.lines(36, y1 + 60, ['Agent', 'alone'], 15, 'rtx', weight=700, step=20)
    py = y1 + 52
    for x in stops:
        d.raw(f'<circle cx="{x:.1f}" cy="{py}" r="5" class="dot"/>')
    d.line([(150, py), (stops[1] - 10, py - 18), (stops[3] + 4, py + 16), (stops[2], py - 10),
            (stops[3] + 20, py - 22), (stops[5] - 4, py + 12)], 'rf', width=2.2)
    d.text(150, y1 + 108, 'improvised, steps skipped', 13, 'rtx', 'start', 500)
    code_icon(d, 470, y1 + 26, 'code', 'iconrf', ask=True)
    d.lines(530, y1 + 52, ['why? what else', 'did it touch?'], 13, 'mu', step=18)
    d.text(670, y1 + 40, 'you re-check', 13, 'rtx', 'start', 600)
    d.lines(670, y1 + 58, ['everything yourself,', 'or you hope'], 13, 'mu', step=18)
    d.raw(f'<circle cx="830" cy="{y1 + 52}" r="14" class="iconrf" stroke-width="1.8"/>')
    d.text(830, y1 + 57, '?', 15, 'rtx', 'middle', 800)

    # agent + Conditor: the same proven route, with ? stops where it asks
    d.rect(20, y2, 840, rh, 'okbg', r=12, stroke=0)
    d.lines(36, y2 + 60, ['Agent +', 'Conditor'], 15, 'okt', weight=700, step=20)
    py = y2 + 58
    d.raw(f'<line x1="150" y1="{py}" x2="{stops[-1] + 4:.1f}" y2="{py}" class="ok" stroke-width="2.6"/>')
    for x in stops:
        d.raw(f'<circle cx="{x:.1f}" cy="{py}" r="6.5" class="okf"/>')
    for k in (1, 2, 4):
        ask_stop(d, stops[k], py - 20)
    d.text(150, y2 + 108, 'the same proven route, every time', 13, 'okt', 'start', 600)
    code_icon(d, 450, y2 + 26, 'code', 'iconok')
    doc_icon(d, 512, y2 + 26, 'the why')
    proof_icon(d, 576, y2 + 26, 'the proof')
    for k, label in enumerate(('tested', 'independently reviewed', 'your go-ahead to merge')):
        yy = y2 + 32 + k * 26
        tick(d, 678, yy - 4)
        d.text(692, yy + 1, label, 13, 'okt', 'start', 600, limit=R + 4 - 692)
    d.text(670, y2 + 112, 'evidence on every change', 13, 'mu')
    return d


PROCESS_OUTCOMES = ROOT / 'evals/records/process-outcomes.json'


def process_outcomes(m):
    """Paired bars per outcome, without and with sdlc, both clients combined, from the trial record."""
    data = json.loads(PROCESS_OUTCOMES.read_text())
    clients = list(data['clients'])

    def combined(variant, outcome):
        counts = [data['results'][variant][c][outcome] for c in clients]
        return sum(p for p, _ in counts), sum(t for _, t in counts)

    rows = [(o['label'], ', '.join(o['cases']) if len(o['cases']) < len(data['requests']) else 'every request',
             combined('without', o['id']), combined('with', o['id'])) for o in data['outcomes']]
    route = data['route']['steps_reached']
    steps = [sum(route[c][i] for c in clients) for i in (0, 1)]
    runs = len(data['requests']) * data['runs_per_request'] * len(clients)
    d = Diagram('process-outcomes', W, 0, 'Process outcomes with and without sdlc',
                f'Paired bars for {len(rows)} outcomes, each the share of the {runs} trial runs it applies to, '
                'without and with sdlc: ' + '; '.join(
                    f'{label}: {round(100 * a / b)}% without and {round(100 * c / e)}% with'
                    for label, _, (a, b), (c, e) in rows) + '.')
    d.heading('Same requests, same models: what sdlc changes',
              f'{len(data["requests"])} requests on a small TypeScript app, {data["runs_per_request"]} runs each '
              f'on {" and ".join(data["clients"][c] for c in clients)}')
    d.legend(L, 78, [('rff', 'Without sdlc (expertise plugins only)'), ('okf', 'With sdlc')])

    x0, bar_w, label_w = 330, 390, 300
    y, bar_h, gap, row_h = 112, 13, 4, 48
    for label, cases, without, with_ in rows:
        d.text(L, y + 14, label, 14, 'tx', 'start', 600, limit=label_w)
        d.text(L, y + 32, cases, 13, 'mu', limit=label_w)
        for k, ((passed, total), cls, tcls) in enumerate(((without, 'rff', 'rtx'), (with_, 'okf', 'okt'))):
            by = y + 4 + k * (bar_h + gap)
            share = passed / total
            d.rect(x0, by, bar_w, bar_h, 'tlite', r=3, stroke=0)
            if passed:
                d.rect(x0, by, max(bar_w * share, 4), bar_h, cls, r=3, stroke=0)
            d.text(x0 + bar_w + 10, by + 11, f'{round(100 * share)}%', 13, tcls, 'start', 700)
            d.text(x0 + bar_w + 62, by + 11, f'{passed}/{total}', 13, 'mu')
        y += row_h
    note = (f'With sdlc ({data["sdlc_commit"]}), every run entered at intake and reached {steps[0]} of {steps[1]} '
            'route steps. The grader looks for markers in files and transcripts, such as acceptance criteria, '
            'decision headings, test files and review delegates; it does not judge their quality.')
    y += 14
    d.lines(L, y, wrap(note, 13, R - L), 13, 'mu', step=18)
    d.h = int(y + 18 * len(wrap(note, 13, R - L)) + 4)
    return d


def lifecycle_ring(m):
    """The work-type cycle condensed: four example work types, each phase's main document, ? gates."""
    data = m.work_types()
    shown = ('epic', 'feature', 'bug', 'incident')
    order = [w['id'] for w in data['work_types']]
    types = [(order.index(t), data['work_types'][order.index(t)]) for t in shown]
    docs = [m.phase_document(p) for p in PHASES]
    d = Diagram('lifecycle-ring', W, 640, 'One lifecycle; each kind of work takes its own route',
                'The seven SDLC phases form a ring around intake, each labelled with its main document. Four of '
                'the eight work types are drawn as colored rings: ' + '; '.join(
                    f'{w["name"].lower()}, {w["summary"]}' for _, w in types) + '. A filled stop runs a phase '
                'fully and a hollow stop checks it and records the result. A question mark between phases is '
                'where the agent asks before going on, and an expertise band of methods and stack plugins runs '
                'along the middle phases. Signals from operation come back through intake.')
    d.text(20, 28, 'One lifecycle. Each kind of work takes its own route.', 16, 'tx', 'start', 700)
    cx, cy, zone = 318, 340, 190
    n = len(PHASES)
    angle = [-90 + i * 360 / n for i in range(n)]
    d.raw(f'<circle cx="{cx}" cy="{cy}" r="{zone}" class="zfill"/>')
    d.raw(f'<path d="{arc_path(cx, cy, zone + 8, angle[1] - 18, angle[4] + 18)}" fill="none" class="metb" '
          f'stroke-width="10"/>')
    for k, (color, work_type) in enumerate(types):
        r = 160 - k * 22
        depth = m.depth(work_type)
        stops = [i for i, phase in enumerate(PHASES) if depth[phase]]
        if len(stops) > 1:
            d.raw(f'<path d="{arc_path(cx, cy, r, angle[stops[0]], angle[stops[-1]])}" fill="none" '
                  f'class="w{color}" stroke-width="5" stroke-linecap="round"/>')
        for i in stops:
            x, y = cx + r * math.cos(math.radians(angle[i])), cy + r * math.sin(math.radians(angle[i]))
            if depth[PHASES[i]] == 'full':
                d.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" class="w{color}f zs" stroke-width="2.5"/>')
            else:
                d.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" class="zfill w{color}" stroke-width="3"/>')
    intake = m.skill('intake', 'activity', 'sdlc')
    d.raw(f'<circle cx="{cx}" cy="{cy}" r="56" class="act" stroke-width="2"/>')
    d.text(cx, cy - 2, intake, 15, 'tx', 'middle', 700)
    d.text(cx, cy + 16, 'every request', 13, 'mu', 'middle', 500)
    for i, phase in enumerate(PHASES):
        a = math.radians(angle[i])
        c, s = math.cos(a), math.sin(a)
        x, y = cx + (zone + 26) * c, cy + (zone + 26) * s
        anchor = 'middle' if abs(c) < 0.3 else ('start' if c > 0 else 'end')
        dy = -18 if s < -0.9 else (6 if s > 0.5 else -4)
        d.text(x, y + dy, phase.capitalize(), 14, 'tx', anchor, 700)
        d.text(x, y + dy + 17, docs[i], 13, 'okt', anchor, 600)
    for i in range(n - 1):
        a = math.radians((angle[i] + angle[i + 1]) / 2)
        ask_stop(d, cx + zone * math.cos(a), cy + zone * math.sin(a))

    x, width = 600, R - 634
    d.text(x, 90, f'Work types ({len(types)} of {len(order)})', 13.5, 'mu', 'start', 700)
    y = 116
    for color, work_type in types:
        d.raw(f'<line x1="{x}" y1="{y}" x2="{x + 24}" y2="{y}" class="w{color}" stroke-width="5" '
              f'stroke-linecap="round"/>')
        d.text(x + 34, y + 5, work_type['id'], 14, f'w{color}f', 'start', 700)
        y = d.lines(x + 34, y + 22, wrap(work_type['summary'], 13, width), 13, 'mu', step=17, limit=width) + 10
    y += 14
    d.text(x, y, 'Around every phase', 13.5, 'mu', 'start', 700)
    items = (('doc', 'Standard documents', 'edited in place, in known homes'),
             ('ask', 'Quality gates', 'asks you; independent review'),
             ('expertise', 'Expertise', 'methods and your stack’s plugins'))
    for k, (kind, title, sub) in enumerate(items):
        yy = y + 26 + k * 46
        if kind == 'expertise':
            d.raw(f'<line x1="{x}" y1="{yy - 6}" x2="{x + 24}" y2="{yy - 6}" class="metb" stroke-width="10" '
                  f'stroke-linecap="round"/>')
        elif kind == 'ask':
            ask_stop(d, x + 12, yy - 6)
        else:
            d.rect(x + 3, yy - 16, 18, 20, 'met', r=3, stroke=1.2)
        d.text(x + 34, yy - 1, title, 14, 'tx', 'start', 700)
        d.text(x + 34, yy + 16, sub, 13, 'mu', limit=R - x - 34)
    y = 620
    d.raw(f'<circle cx="{L + 3}" cy="{y - 5}" r="6.5" class="lnf"/>')
    d.text(L + 16, y, 'runs fully', 13, 'mu')
    d.raw(f'<circle cx="{L + 107}" cy="{y - 5}" r="5.5" class="bg ln" stroke-width="2.5"/>')
    d.text(L + 120, y, 'checked and recorded', 13, 'mu')
    d.text(310, y, 'Signals from operation come back through intake.', 13, 'mu')
    return d


# ----------------------------------------------------------------------------------------------
# deliver: a milestone's tickets on the phase lanes, in the scenario idiom.
TIER_CLASS = {'deep': ('tdeep', 'bg'), 'standard': ('tstd', 'tx'), 'light': ('tlite', 'tx')}


def capability_tiers():
    """The capability tiers, in order, from the work-order port."""
    schema = json.loads((ROOT / 'plugins/sdlc/skills/system/references/ports/work-order.schema.json').read_text())
    tiers = [o['const'] for o in schema['$defs']['capability']['oneOf']]
    if tiers != list(TIER_CLASS):
        raise ValueError(f'capability tiers {tiers} no longer match the diagram classes {list(TIER_CLASS)}')
    return tiers


def deliver_milestone(m):
    """deliver in the scenario idiom: phase lanes, numbered stops, the tickets of each step as short routes."""
    deliver = m.skill('deliver', 'workflow', 'sdlc')
    for name in ('plan', 'intake', 'design', 'implement', 'test', 'review', 'release'):
        m.skill(name, 'activity', 'sdlc')
    tiers = capability_tiers()
    data = m.work_types()
    ids = [w['id'] for w in data['work_types']]
    epic, feature = ids.index('epic'), ids.index('feature')
    lanes = ('planning', 'requirements', 'design', 'implementation', 'testing', 'deployment')
    d = Diagram('deliver-milestone', W, 640, f'{deliver}: a milestone\'s tickets, each on its own route',
                f'Lanes are the SDLC phases from planning to deployment, and time runs left to right. plan cuts the '
                f'milestone into tickets; {deliver} shows the first batch and asks, then runs the tickets of each step '
                f'together. Each ticket is checked at intake and runs implement and test in its own worktree, with a '
                f'capability tier: deep, standard or light. A grader also checks the R2 and R3 tickets. Two tickets '
                f'that change the same migration run one after another. A ticket that needs a design decision is '
                f'blocked and goes back to design or to you. After the last step, one review covers the whole '
                f'milestone, and you start release with /release.')
    d.heading(f'{deliver}: a milestone\'s tickets, each on its own route',
              'The epic\'s build phases, run once per ticket and in parallel where tickets do not collide')
    lw, top, rh = 132, 92, 46
    reads = {'planning': 'tickets, tracker', 'requirements': 'SRS IDs cited', 'design': 'SDD sections, ADRs',
             'implementation': 'PR per ticket', 'testing': 'CI and grader', 'deployment': 'release note'}
    for i, lane in enumerate(lanes):
        y = top + i * rh
        if i % 2 == 0:
            d.rect(L, y, R - L, rh, 'zfill', r=0, stroke=0)
        d.text(L + 10, y + rh / 2 - 2, lane.capitalize(), 14, 'tx', 'start', 600)
        d.text(L + 10, y + rh / 2 + 15, reads[lane], 13, 'mu', limit=lw + 20)
    bottom = top + len(lanes) * rh

    def Y(lane):
        return top + lanes.index(lane) * rh + rh / 2

    def stop(x, y, n, color):
        d.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" class="w{color}f"/>')
        d.text(x, y + 4.5, str(n), 13, 'bg', 'middle', 700)

    def tier_dot(x, y, tier, graded):
        cls = TIER_CLASS[tier][0]
        if graded:
            d.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" class="grd" stroke-width="2.2"/>')
        d.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" class="{cls}" stroke-width="1.6"/>')

    def hollow(x, y, color):
        d.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" class="bg ln" stroke-width="2.5"/>')

    # steps of the milestone, as in plan's step table
    s0, sw = 292, 150
    steps = [
        [('T1', 'standard', False), ('T2', 'light', False), ('T3', 'deep', True)],
        [('T4', 'standard', False), ('T5', 'deep', True), ('T6', 'standard', None)],
        [('T6', 'standard', False), ('T7', 'standard', False)],
    ]
    coord_y = Y('planning')
    x_plan, x_deliver, x_review, x_release = 190, 246, 792, 834
    end_x = s0 + len(steps) * sw
    for k in range(len(steps)):
        x1 = s0 + k * sw
        d.text(x1 + sw / 2, top - 8, f'step {k + 1}', 13, 'mu', 'middle', 700)
        if k:
            d.raw(f'<line x1="{x1}" y1="{top}" x2="{x1}" y2="{bottom}" class="ln" stroke-width="1" '
                  'stroke-dasharray="2 4"/>')
    # the coordinator: plan, deliver, then the loop along the planning lane, review and release
    d.raw(f'<path d="M{x_plan} {coord_y} L{x_deliver} {coord_y}" class="w{epic}" fill="none" stroke-width="3.5"/>')
    d.raw(f'<path d="M{x_deliver} {coord_y} L{end_x} {coord_y}" class="w{epic}" fill="none" stroke-width="3.5" '
          'stroke-dasharray="8 6"/>')
    d.raw(f'<path d="M{end_x} {coord_y} L{x_review} {Y("implementation")} L{x_release} {Y("deployment")}" '
          f'class="w{epic}" fill="none" stroke-width="3.5" stroke-linejoin="round"/>')
    positions, blocked_at = {}, None
    for k, tickets in enumerate(steps):
        for j, (tid, tier, graded) in enumerate(tickets):
            x = s0 + k * sw + 34 + j * 42
            blocked = graded is None
            last = 'design' if blocked else 'testing'
            route = [('planning', x), ('requirements', x), ('design', x)] + (
                [] if blocked else [('implementation', x), ('testing', x)])
            path = ' L'.join(f'{px:.1f} {Y(lane):.1f}' for lane, px in route)
            cls = 'rf' if blocked else f'w{feature}'
            dash = ' stroke-dasharray="5 4"' if blocked else ''
            d.raw(f'<path d="M{path}" class="{cls}" fill="none" stroke-width="2.2"{dash}/>')
            hollow(x, coord_y, feature)
            hollow(x, Y('requirements'), feature)
            if not blocked:
                hollow(x, Y('design'), feature)
            if blocked:
                d.raw(f'<circle cx="{x:.1f}" cy="{Y("design"):.1f}" r="6.5" class="iconrf" stroke-width="2.2"/>')
                blocked_at = x
                d.text(x, Y('deployment') + 5, tid, 13, 'rtx', 'middle', 700)
            else:
                tier_dot(x, Y('implementation'), tier, False)
                tier_dot(x, Y('testing'), tier, graded)
                d.text(x, Y('deployment') + 5, tid, 13, 'tx', 'middle', 700)
            positions.setdefault(tid, []).append(x)
    # the blocked ticket's label sits above the later lines
    d.rect(blocked_at + 9, Y('design') - 22, text_width('a design decision', 13, 700) + 8, 36, 'zfill', r=4, stroke=0)
    d.text(blocked_at + 13, Y('design') - 8, 'blocked: needs', 13, 'rtx', 'start', 700)
    d.text(blocked_at + 13, Y('design') + 9, 'a design decision', 13, 'rtx', 'start', 600)
    # shared state runs in order: T3 then T5 change the same migration
    xa, xb = positions['T3'][0], positions['T5'][0]
    yl = Y('deployment') + 12
    dip = bottom + 14
    d.raw(f'<path d="M{xa} {yl} C{xa} {dip} {xb} {dip} {xb} {yl}" class="ln" fill="none" '
          f'stroke-width="1.6" stroke-dasharray="2 3" marker-end="url(#deliver-milestone-arrow)"/>')
    d.text(xb + 14, bottom + 12, 'same migration: T5 waits for T3', 13, 'mu', 'start', 600)
    # numbered stops
    stop(x_plan, coord_y, 1, epic)
    stop(x_deliver, coord_y, 2, epic)
    ask_stop(d, x_deliver + 20, coord_y - 20, r=8)
    stop(x_review, Y('implementation'), 4, epic)
    stop(x_release, Y('deployment'), 5, epic)
    ask_stop(d, x_release, Y('deployment') - 24, r=8)
    stop(s0 + 2, coord_y, 3, epic)

    # numbered list, as in the scenarios
    y = bottom + 44
    rows = [(1, 'plan', 'tickets, step table, a tier and check for each'),
            (2, deliver, 'before any code, asks you to start and confirms model use'),
            (3, 'each ticket', 'light checks: ready, cited requirements and design hold; then implement and test'),
            (4, 'review', 'the whole milestone, once, at the deep tier'),
            (5, 'release', 'you start it with /release')]
    name_w = max(text_width(r[1], 13, 700) for r in rows) + 12
    for i, (n, label, out) in enumerate(rows):
        yy = y + i * 22
        d.text(L + 10, yy, str(n), 13, 'mu', 'middle', 700)
        d.text(L + 26, yy, label, 13, 'tx', 'start', 700)
        d.text(L + 26 + name_w, yy, out, 13, 'mu', limit=R - L - 40 - name_w)
    y += len(rows) * 22 + 10
    # legend
    d.text(L, y + 1, 'tier:', 13, 'tx', 'start', 700)
    x = L + text_width('tier:', 13, 700) + 8
    for tier in tiers:
        d.raw(f'<circle cx="{x + 7}" cy="{y - 4}" r="6.5" class="{TIER_CLASS[tier][0]}" stroke-width="1.6"/>')
        d.text(x + 20, y + 1, tier, 13, 'mu')
        x += 20 + text_width(tier, 13) + 18
    d.raw(f'<circle cx="{x + 9}" cy="{y - 4}" r="9" class="grd" stroke-width="2.2"/>')
    d.text(x + 24, y + 1, 'graded (R2–R3)', 13, 'mu')
    x += 24 + text_width('graded (R2–R3)', 13) + 18
    d.raw(f'<circle cx="{x + 7}" cy="{y - 4}" r="5.5" class="bg ln" stroke-width="2.5"/>')
    d.text(x + 20, y + 1, 'light check', 13, 'mu')
    x += 20 + text_width('light check', 13) + 18
    ask_stop(d, x + 8, y - 4, r=8)
    d.text(x + 22, y + 1, 'asks you', 13, 'mu')
    y += 26
    note = (f'Dashed purple is {deliver} taking the ready tickets, recording each result and starting the next step. '
            'State stays where the project already keeps it: ticket status and rulings in the tracker, evidence in '
            'the pull request, the step table in the project plan and the current focus in the engagement state, both on '
            'the default branch. Only code waits on the integration branch.')
    d.lines(L, y, wrap(note, 13, R - L), 13, 'mu', step=18)
    d.h = int(y + 18 * len(wrap(note, 13, R - L)) + 4)
    return d


def opt_in(m):
    d = Diagram('opt-in', W, 388, 'The process is opt-in: switch a project on with /letsgo',
                'Three columns. Not switched on: the agent works as usual, expertise skills still load, a named '
                'activity still runs, and it suggests /letsgo once when the work looks meant to last. /letsgo, '
                'which only you start, asks the scope and where work records go, writes .conditor.md and hands '
                'the work on. Switched on: every request starts at intake and follows its route, with a '
                'work record, stops that ask and an expertise search at each step. Below, a folder named work '
                'holds a .conditor.md that switches on the repositories under it, one subfolder has a file that '
                'says process: off, and a sketches folder with no file is not switched on.')
    d.text(20, 26, 'The process is opt-in. You switch a project on with /letsgo.', 16, 'tx', 'start', 700)
    top, h = 76, 184
    for x, label in ((20, 'Not switched on'), (330, 'Only you start it'), (568, 'Switched on')):
        d.text(x, 62, label, 13.5, 'mu', 'start', 700)

    # not switched on: the agent works as usual
    d.rect(20, top, 284, h, 'card', r=12, stroke=1.2)
    d.text(36, top + 30, 'The agent works as usual', 14, 'tx', 'start', 700)
    d.lines(36, top + 56, ['expertise skills still load', 'a named activity still runs'], 13, 'mu', step=20)
    ask_stop(d, 45, top + 124)
    d.text(62, top + 128, 'suggests /letsgo once,', 13, 'askt', 'start', 700)
    d.text(62, top + 148, 'when the work looks meant to last', 13, 'mu', limit=304 - 62)

    # /letsgo
    cx = 436
    d.line([(304, top + h / 2), (560, top + h / 2)], 'ln', width=2)
    w = text_width('/letsgo', 15, 700) + 28
    d.rect(cx - w / 2, top + h / 2 - 17, w, 34, 'wf', r=8, stroke=1.6)
    d.text(cx, top + h / 2 + 5.5, '/letsgo', 15, 'tx', 'middle', 700)
    ask_stop(d, 344, top + 22)
    d.lines(360, top + 26, ['asks the scope and', 'where records go'], 13, 'tx', step=18)
    d.lines(330, top + 140, ['writes .conditor.md,', 'hands the work on'], 13, 'tx', step=18)

    # switched on: every request starts at intake
    d.rect(560, top, 300, h, 'okbg', r=12, stroke=0)
    d.text(576, top + 30, 'Every request starts at intake', 14, 'okt', 'start', 700)
    rows = flow([(n, chip_class(m, n)) for n in ('intake', 'analyze', 'design', 'implement', 'test', 'review')],
                268)
    end = draw_flow(d, 576, top + 46, rows)
    for k, label in enumerate(('a work record for every request', 'stops that ask before moving on',
                               'an expertise search at each step')):
        yy = end + 26 + k * 20
        tick(d, 582, yy - 4, r=6)
        d.text(594, yy + 1, label, 13, 'okt', 'start', 500, limit=R - 594)

    # where the file sits decides what it covers
    y = 300
    d.text(20, y - 10, 'Where the file sits decides what it covers', 13.5, 'mu', 'start', 700)
    d.rect(20, y, 560, 70, 'zact', r=10, stroke=1.4)
    d.text(36, y + 28, 'work/', 14, 'tx', 'start', 700)
    d.text(36, y + 50, '.conditor.md: process: on', 13, 'mu')
    px = 212
    for label in ('api/', 'web/'):
        px += d.pill(px, y + 21, label, 'act', 13, 28) + 8
    d.rect(366, y + 11, 200, 48, 'card', r=8, stroke=1.2)
    d.text(380, y + 31, 'scratch/', 13.5, 'tx', 'start', 700)
    d.text(380, y + 50, '.conditor.md: process: off', 13, 'mu', limit=566 - 380)
    d.rect(600, y, 260, 70, 'gen', r=10, stroke=1.4)
    d.text(616, y + 28, 'sketches/', 14, 'tx', 'start', 700)
    d.text(616, y + 50, 'no file: not switched on', 13, 'mu')
    return d



def whereami(m):
    d = Diagram('whereami', W, 420, 'Where am I: find the position and correct the course',
                'Four stages from left to right. whereami reads the conversation, documents, work items and code. '
                'It reports where each system is on the path from requirements to release, with the gap '
                'behind the current position marked as off course. You answer: what is settled and which '
                'corrections to accept. A correction then goes to its step on the route or becomes a new work item, '
                'and intake sets the route; a gap nothing depends on is left alone. Nothing is written before you answer.')
    d.text(20, 26, 'Where am I? Find the position, then correct the course.', 16, 'tx', 'start', 700)

    # what it reads
    top, h = 76, 196
    d.text(20, 62, 'Reads what exists', 13.5, 'mu', 'start', 700)
    d.rect(20, top, 184, h, 'card', r=12, stroke=1.2)
    for k, (label, sub) in enumerate((('This conversation', 'decisions only made here'),
                                      ('Documents', 'whatever they are called'),
                                      ('Work items', 'tracker, pull requests'),
                                      ('Code', 'what is built and tested'))):
        d.text(34, top + 28 + k * 44, label, 14, 'tx', 'start', 700)
        d.text(34, top + 46 + k * 44, sub, 13, 'mu', limit=164)

    # the report: a track per system
    x0, x1 = 236, 860
    d.line([(204, top + h / 2), (x0, top + h / 2)], 'ln', width=2)
    d.text(x0, 62, 'Reports where you are', 13.5, 'mu', 'start', 700)
    d.rect(x0, top, x1 - x0, h, 'okbg', r=12, stroke=0)
    names = ('Requirements', 'Design', 'Build', 'Test', 'Release')
    xs = [370 + i * 108 for i in range(5)]
    for x, n in zip(xs, names):
        d.text(x, top + 28, n, 13, 'mu', 'middle', 600)
    rows = (('API', 2, 1, 'coded with no decision on conflicts'), ('Web app', 1, None, 'you are here'))
    for i, (name, here, gap, note) in enumerate(rows):
        y = top + 66 + i * 74
        d.text(x0 + 16, y + 5, name, 14, 'tx', 'start', 700)
        d.line([(xs[0], y), (xs[here], y)], 'ln', end=False, width=2.4)
        d.line([(xs[here], y), (xs[-1], y)], 'ln', end=False, width=1.4, dash='3 5')
        for k, x in enumerate(xs):
            if k == gap:
                ask_stop(d, x, y, r=10)
            elif k < here:
                tick(d, x, y, r=9)
            elif k == here:
                d.raw(f'<circle cx="{x}" cy="{y}" r="11" class="act" stroke-width="3"/>')
            else:
                d.raw(f'<circle cx="{x}" cy="{y}" r="6" class="bg ln" stroke-width="1.6"/>')
        if gap is not None:
            d.text(xs[gap], y + 30, 'off course: ' + note, 13, 'askt', 'middle', 700)
        else:
            d.text(xs[here], y + 30, note, 13, 'okt', 'middle', 700)

    # the answer, and what each correction becomes
    y = 316
    ask_stop(d, 30, y + 34)
    d.text(48, y + 30, 'You answer', 14, 'askt', 'start', 700)
    d.lines(48, y + 49, ['what is settled, and', 'what to correct'], 13, 'mu', step=17)
    d.line([(192, y + 34), (236, y + 34)], 'ln', width=2)
    cards = (('No later effect', 'left alone'), ('On the route', 'its step handles it'),
             ('Separate work', 'a new work item'))
    d.text(236, y - 12, 'Each correction', 13.5, 'mu', 'start', 700)
    for k, (a, b) in enumerate(cards):
        x = 236 + k * 162
        d.rect(x, y, 154, 68, 'gen' if k == 0 else 'card', r=10, stroke=1.2)
        d.text(x + 12, y + 28, a, 13, 'tx', 'start', 700, limit=136)
        d.text(x + 12, y + 48, b, 13, 'mu', limit=136)
    # both of the last two go on to intake
    d.line([(475, y + 68), (475, y + 80), (740, y + 80), (740, y + 34), (764, y + 34)], 'ln', width=2)
    d.line([(714, y + 34), (740, y + 34)], 'ln', end=False, width=2)
    d.pill(766, y + 19, 'intake', chip_class(m, 'intake'), 14, 30)
    d.text(R, y + 68, 'sets the route', 13, 'mu', 'end')
    d.h = 404
    return d


FIGURES = {
    'conditor-contrast': conditor_contrast,
    'lifecycle-ring': lifecycle_ring,
    'process-outcomes': process_outcomes,
    'conditor-overview': conditor_overview,
    'opt-in': opt_in,
    'whereami': whereami,
    'lifecycle-threads': lifecycle_threads,
    'strategy-cycle': strategy_cycle,
    'roles-lifecycle': roles_lifecycle,
    'artifacts-planes': artifacts_planes,
    'skill-anatomy': skill_anatomy,
    'capabilities-connect': capabilities_connect,
    'factory-fit': factory_fit,
    'repo-map': repo_map,
    'work-type-cycle': work_type_cycle,
    'deliver-milestone': deliver_milestone,
    'scenario-new-application': lambda m: scenario(m, 'scenario-new-application'),
    'scenario-large-feature': lambda m: scenario(m, 'scenario-large-feature'),
    'scenario-feature': lambda m: scenario(m, 'scenario-feature'),
    'scenario-bug': lambda m: scenario(m, 'scenario-bug'),
    'scenario-incident': lambda m: scenario(m, 'scenario-incident'),
    'scenario-security-advisory': lambda m: scenario(m, 'scenario-security-advisory'),
    'scenario-product-insight': lambda m: scenario(m, 'scenario-product-insight'),
    'scenario-spike': lambda m: scenario(m, 'scenario-spike'),
}

RETIRED = re.compile(r'(?<![\w-])(refine|develop|write-spec|code-review|guide-[a-z-]+|design-system|'
                     r'design-security|staff)(?![\w-])', re.I)
