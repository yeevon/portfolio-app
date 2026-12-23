# Portfolio website

Read `site/content.json` and build a one-page personal portfolio website from it: `site/index.html` and `site/styles.css`. Do not read or edit anything else. If `reviews/build.json` exists, it lists defects a reviewer found in your last version: fix every one of them.

## Content rules

- Plain static HTML and CSS. No JavaScript, no external fonts, scripts, stylesheets or images: the page must work offline from the file system. The only external links allowed are `mailto:`, the LinkedIn address from `content.json` (write it as `https://www.` plus the address) and the GitHub address from `content.json` (write it as `https://` plus the address). Use the local `favicon.svg` for the page favicon and inline SVG icons for the contact links.
- `<html lang="en">`, a `<title>`, `<meta name="viewport" content="width=device-width, initial-scale=1">`, a `<meta name="description">`, Open Graph and Twitter card tags with an absolute `preview.png` image URL, `<link rel="icon" type="image/svg+xml" href="favicon.svg">`, and `<link rel="stylesheet" href="styles.css">`.
- A `<header id="contact">` holding the one `<h1>` with the name and, under it, the headline as a `<p>` (not a heading), with the icon-only contact links (email, LinkedIn, GitHub) and a labeled resume PDF download (`resume.pdf`) on the same row as the name, vertically centered with it and aligned to the right; the headline sits underneath. The `<header>` comes first in `<body>`, followed by a `<nav>` that holds a `<ul>` of links to the sections, then `<main>`.
- `<main>` holds one `<section>` per id, in this order: `about` (summary), `experience`, `education` (education and certifications), `skills`. Each section starts with an `<h2>`. Headings never skip a level: `h1`, then `h2` sections, then `h3` for roles and skill groups.
- Experience: one `<article>` per role in `content.json`, in order, showing title, company, dates and every highlight as written. Roles with no highlights render as a single compact line with title, company and dates. Skills: every group and every item. Education: every education and certification entry.
- Show all text from `content.json` exactly as written. Do not add new facts, numbers or claims of your own. The footer may say only the name and the year 2026.

## Design direction

Make it look like a considered personal site, not a default stylesheet:

- One content column about 46rem wide, centered. The header, nav, sections and footer all share that same column, so their left edges line up.
- Typography: system font stack, body 1.05rem to 1.125rem with line-height about 1.65, a clear scale (name about 2.5rem, section headings about 1.5rem, role titles about 1.15rem). The headline is a lighter, smaller line under the name.
- One accent color, used for links, the section heading rule and the role dates. Define colors, spacing and the accent as CSS custom properties in `:root`, and use them throughout.
- Experience entries are separated clearly: a subtle border or card per role, company and dates on one muted line under the title, comfortable spacing between highlights.
- Skills render as compact wrapped chips or tags, grouped under their group heading, not as long bullet lists.
- Vertical rhythm: about 2.5rem to 3.5rem between sections, not more.
- The sticky nav is a horizontal list that wraps cleanly on narrow screens. Links have a visible hover and focus style.
- Contact is part of the top header, not its own section: the email, LinkedIn and GitHub show as icon-only link buttons (with `aria-label` and `title` for accessibility), using inline SVG icons and no visible URL text, aligned to the right of the name; the resume download is a compact labeled button alongside them.
- Mobile (under 640px): the same column with smaller side padding, readable at 390px wide, no horizontal scrolling. Because the sticky nav wraps to two lines on narrow screens, set `scroll-margin-top: 7rem` on sections so anchored headings clear it.
- Dark mode through `prefers-color-scheme: dark` redefining the custom properties. Text and background contrast must stay high in both modes.
- Add a small `@media print` rule that hides the nav and removes the backgrounds.
