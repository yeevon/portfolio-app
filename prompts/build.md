# Portfolio website

Read `site/content.json` and build a one-page personal portfolio website from it: `site/index.html` and `site/styles.css`. Do not read or edit anything else.

Requirements:

- Plain static HTML and CSS. No JavaScript, no external fonts, scripts, stylesheets or images: the page must work offline from the file system. The only external links allowed are `mailto:` and the LinkedIn address from `content.json`.
- `<html lang="en">`, a `<title>`, `<meta name="viewport" content="width=device-width, initial-scale=1">`, and `<link rel="stylesheet" href="styles.css">`.
- One `<h1>` holding the name from `content.json`. Show the headline under it.
- A top `<nav>` with links to these sections, each a `<section>` with the matching `id`: `about` (summary), `experience`, `skills`, `education` (education and certifications), `contact` (email and LinkedIn).
- Experience: one entry per role in `content.json`, in order, showing title, company, dates and every highlight as written. Skills: every group and every item. Education: every education and certification entry.
- Show all text from `content.json` exactly as written. Do not add new facts, numbers or claims of your own. The footer may say only the name and the year 2026.
- `styles.css`: readable typography, a max content width, sensible spacing, a responsive layout with at least one `@media` rule, and enough contrast for body text. Support dark mode with `prefers-color-scheme`.
