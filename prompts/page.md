# Page markup

Write `site/index.html` from `plan/content.json`, following `plan/design.md`. Someone else is writing `site/styles.css` at the same time from the same brief, so follow the brief's structure exactly and use only classes listed in `plan/classes.json`.

- Semantic HTML5: `lang`, viewport and description metas, a title, one `h1`, ordered headings, `header`, `nav`, `main`, `footer`.
- Link `styles.css`. No scripts, inline styles, `style` elements, or external assets. Inline SVG icons are fine.
- Sections with ids `summary`, `experience`, `projects`, `skills`, `education`, `books`, each linked from the nav.
- Show all the content from `plan/content.json` with its wording unchanged.
- The resume link is `<a href="resume.pdf" download>` with clear text such as "Download resume".
- External links (LinkedIn, GitHub, projects) use `target="_blank" rel="noopener"`.
- In the hero, mark the elements a recruiter needs with a `data-glance` attribute, one each: `name`, `title`, `availability`, `location`, `facts`, `email`, `linkedin`, `github`, `resume`. The value is on the element that shows it.
- Show each book's status as "Reading now" or "Read". Nothing on the page calls the books samples.
- Put the `built_with` text in an element with `id="built-with"` inside `#projects`, before the project cards. Only the word "jochi-loop" in that sentence is a link to its `url`; the rest is plain text. The footer has a second link to that `url` with the text "Built with jochi-loop".
- No phone number anywhere.

The site already exists and its look is approved. If a file you write is already there, make only the changes the sources, the prompts and the plan now require, and leave everything else as it is.
