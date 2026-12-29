# Stylesheet

Write `site/styles.css` following `plan/design.md`. Someone else is writing `site/index.html` at the same time from the same brief, so style every class listed in `plan/classes.json` by its stated purpose, and do not depend on markup details the brief does not state. If `site/index.html` already exists, read it and make the styles fit it.

- Plain CSS, system font stack, custom properties for the palette and spacing. No `@import`, web fonts, or external URLs.
- Clean and professional: clear hierarchy, generous spacing, content cards with soft `box-shadow`, readable line length, body text at least 16px.
- At 1440x900 the whole hero (name, title, availability, location, facts, links, resume button) fits on the first screen, with the resume button the most prominent action.
- Works at 390px wide with no horizontal scrolling. Use media queries. Do not use `vh` units.
- Text contrast of at least 4.5:1. Visible `:focus-visible` styles. Respect `prefers-reduced-motion`.

The site already exists and its look is approved. If a file you write is already there, make only the changes the sources, the prompts and the plan now require, and leave everything else as it is.
