# Prototype foundations

Read when building or changing the shared system of a clickable prototype (see [specified prototypes](specified-prototypes.md)). It lists what the system needs so that page builders can compose every specified screen without styling anything themselves. Choices of palette, type and shape come from the product; [visual craft](visual-craft.md) and [visual principles](visual-principles.md) own them.

Keep the prototype to plain HTML, CSS and JavaScript that opens from a local file with no build step and no network requests. Reviewers then open it anywhere, and the prototype cannot depend on a service that changes.

## Files and ownership

| Part | Contents |
| --- | --- |
| One stylesheet | Tokens, base styles, layout primitives and components; the only stylesheet pages link |
| Component functions | Pure functions that turn a data object into markup (a row, a badge, an avatar), plus one function that wires shared behaviour such as menus, dialogs and keyboard handling |
| Icon registry | Inline SVG icons by stable name, one stroke width and grid, coloured by the current text colour |
| Mock data | One module built from the canon in the data shapes' exact form |
| Catalogue page | Every token, component and state, rendered with the real files in light and dark |
| Conventions | How to link the files, which token to use when, how to request a missing piece, and the change list |

Fonts are self-hosted with their licences. The system owner owns all of these files; page builders only read them.

## Tokens

- Name tokens by role (background, foreground, card, muted, primary, border, ring and their foreground partners), not by value, so a theme or a later application can remap them.
- For each status tone (danger, warning, success, info, neutral) define a fill, a text ink that passes 4.5:1 on its own tinted background, and the tinted background itself. Text on a coloured background always uses the ink and tint pair; this removes most contrast defects.
- A perceptually even colour space such as OKLCH makes ink and tint pairs and dark equivalents predictable by lightness.
- Define the type scale, line heights, a spacing grid, control heights, radius by role (control, row, group, floating layer, person), shadow levels, motion durations and easings with a reduced-motion override, layout widths, breakpoints and layering order. Components reference tokens only.
- Give each kind of item the product shows a fixed hue and glyph, applied through a data attribute, separate from status colour. Colour is never the only signal.

Dark mode is designed, not inverted: the same hue family with distinct surface steps, the primary kept as a fill, and light ink variants for status text. Select the mode from a URL parameter first, then a stored preference, then the system setting, applied before first paint. The URL parameter also makes screenshots deterministic. A catalogue section computes contrast from the live tokens for both modes.

## Components and states

Derive the component list from the screen specifications: list every component they name or imply, then build each. Add something no specification uses only if several screens will need it.

Show every component in every state that applies: default, hover, focus, active, disabled, loading, empty, error with recovery, selected, partial or withheld, success, long text, missing optional fields and narrow width. State coverage is what lets a page builder render a specified state without inventing it.

## Mock data

Build the mock data once, from the canon, in exactly the field names, enums and nullability of the data shapes, so screens behave as they will against the real interface. Fix "now" so relative dates are stable. Include a named fixture for every variant the screens handle (empty list, error, withheld count, partial record, stale data) and note which journeys use each. Vary title lengths, names and counts, and leave some optional fields empty, so truncation and fallbacks are exercised. Pages never contain data of their own.

## Theming

A theme mechanism costs little at the start and makes direction reviews cheap: the user compares directions on identical content. A theme redefines tokens under its own selector and may add fonts or component overrides; it never changes page markup, copy or behaviour. Components expose data attributes for kind, status, tone and icon so a theme can restyle them without touching pages.

## Change list

The conventions file keeps a dated list of system changes: what changed, the component, function or fixture that provides it, and the pages that must adopt it. Page builders read it before resuming work, and reviewers use it to check that each listed page adopted the change.

## Done when

- Every component the specifications use renders in every applicable state on the catalogue page, in both modes, with no console errors.
- The contrast section passes in both modes.
- A page builder can compose any specified screen using only existing components, tokens and fixtures, and the conventions say how to request a missing one.
- The catalogue screenshots in light, dark and narrow widths have been inspected and their defects repaired.
