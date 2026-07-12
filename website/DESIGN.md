# Website Design System

**Reference:** `website/design-concept.png`

## Direction

Editorial European research site: true white background, deep navy type, teal actions and fine blue-gray rules. The composition uses open bands and a Swiss-style grid rather than card stacks. It must feel independent, serious and technically literate without resembling an EU institution.

## Allowed first-viewport copy

- Vericorvia
- Research, White paper, Policy proposal, Roadmap, Contribute
- Can Europe preserve the relationship between a commercial event, its invoice, its payment and its accounting evidence?
- Vericorvia is an independent research initiative examining whether Europe's legal and technical framework can reliably preserve the link between commercial events, invoices, payments and accounting evidence across systems and borders.
- This is evidence-first research, not an approved standard.
- Read the evidence
- Download executive summary
- Order, Invoice, Payment, Accounting

## Tokens

- Background: `#ffffff`
- Navy: `#0f2e50`
- Body ink: `#1a3046`
- Teal: `#007f83`
- Teal dark: `#00666a`
- Pale evidence band: `#eef6fa`
- Pale line: `#cad9e2`
- Muted: `#596f82`
- Container: `1180px`
- Radii: minimal, `0-4px`; avoid pill geometry.
- Shadow: only a restrained button lift.

## Typography

System sans-serif stack. Strong navy headings, compact line heights, readable body at 16-18px. UI controls use deliberate 14-15px semibold text.

## Components

- Simple text navigation and one mobile toggle.
- Solid and outline rectangular actions.
- Open transaction-chain diagram.
- Evidence columns separated by rules.
- Hypothesis selector with accessible buttons and one changing detail region.
- Horizontal roadmap at desktop, vertical at mobile.
- Open contribution columns and one outlined action panel.

## Responsive behavior

- Desktop hero uses two columns; mobile stacks copy then chain.
- Evidence/hypothesis/contribution columns become a single flow.
- Roadmap becomes a vertical rail.
- Navigation collapses behind a labeled button.
- No horizontal scrolling at 320px.

## Motion

Short reveal on initial load and hypothesis selection only. Disable under `prefers-reduced-motion`.
