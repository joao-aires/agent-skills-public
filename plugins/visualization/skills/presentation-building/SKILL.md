---
name: presentation-building
description: >-
  Creates a single-file HTML slide deck with narrative, visual direction and layout. Use when
  someone asks for slides, a deck or a presentation.
disable-model-invocation: true
metadata:
  kind: activity
  domain: visualization
  phase: cross-phase
  scope: generic
  invocation: user
---

# Build a presentation around its message

Create or refine a portable single-file HTML deck, with local attachments when needed, and stop at the requested deck with its source and rendering checked. Establish the audience, purpose, key message, presentation setting and accepted visual identity before choosing slide layouts. Preserve the requested format and scope. This skill's HTML approach is a particular deliverable, not a requirement for all presentation work.

## At a glance

- **First:** Establish the audience, purpose, key message, setting and accepted visual identity.
- **Produces:** A single-file HTML deck with any local attachments.
- **Stops at:** The requested deck with its source and rendering checked, in normal, fullscreen and narrow views. It does not install or publish.
- **Next:** None by default. Install or publish only if the request says so.

## Shape the narrative and visual direction

Decide what the audience should understand or choose by the end, then arrange the argument that gets them there. Use supplied evidence to establish the situation, explain the consequential choice and support the recommendation. Give each slide a distinct contribution to that argument, with enough context that its main claim is understandable.

Choose the visual form after deciding what the slide needs to explain. A comparison needs common dimensions. A sequence needs meaningful order. A diagram needs relationships. An image needs a reason to carry attention. Preserve the author's voice and distinguish facts, illustrative examples and proposals. Remove repeated claims and divide dense material when doing so improves the explanation, without inventing a fixed slide count or card arrangement.

Derive typography, palette, density and motion from the brief. Reuse an accepted deck's identity during ordinary edits. The original dark scroll-driven profile is available as a starting point. Its colors, title patterns and component counts are examples to adapt to the audience and content.

## Construct with the existing resources

| Need | Resource |
| --- | --- |
| HTML construction or repair | [Implementation guide](references/html-guide.md): skeleton conventions, component catalogue, fullscreen behavior and known rendering issues. |
| A suitable starting document | [Presentation skeleton](references/presentation-skeleton.html). |
| Useful chronology or a requested timeline | [Timeline addon](references/addons/timeline.html); preserve its integration contract. |

Load only resources relevant to the actual construction.

Keep the HTML/CSS/JS portable and assets reachable. Reuse tokens and shared components, preserve unique slide identity and navigation, and handle dense content through appropriate grouping or targeted layout changes. Animation should support the message, respect reduced motion and leave all content available.

## Inspect every delivered slide

Render the actual deck in its intended normal/fullscreen settings and relevant narrow layout. Check complete text and images, dense slides, contrast, keyboard/navigation, slide count and optional addons. Diagnose hidden content through DOM, layout and animation state, then verify the repair across affected slides. Example CSS or a successful file write cannot establish visual correctness.

Deliver the HTML/assets paths, actual checks and any remaining presentation or source-evidence gaps. Preserve useful existing resources. Install or publish only within the requested scope.
