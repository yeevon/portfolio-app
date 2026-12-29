# Content and design brief

Plan a one-page portfolio site for a software developer. Read everything in `source/`; `source/owner-notes.md` wins on conflicts. Every fact must come from `source/`. Do not invent or inflate anything.

Write three files.

`plan/content.json`, an object with exactly these keys:

- `name`, `title` (short, software development focus), `availability`, `location`: strings
- `tagline`: one plain sentence of at most 25 words saying what he builds
- `summary`: 40 to 80 words, first person, no buzzwords
- `facts`: 4 to 6 objects `{"value", "label"}`, the strongest facts for a recruiter (for example years of experience, clearance, a measured result). `value` is at most 12 characters.
- `links`: `{"email": "mailto:...", "linkedin": "https://...", "github": "https://..."}`
- `experience`: newest first, objects `{"role", "company", "dates", "highlights"}`. `company` and `dates` are copied exactly from the resume. Give the three newest roles 3 or 4 highlights of at most 30 words, leading with the result; older roles 0 or 1. Include every role in the resume, the "Earlier" ones too.
- `projects`: objects `{"name", "url", "description", "tech"}`; `description` is at most 45 words saying what it does and why it matters, `tech` a list
- `skills`: 4 to 6 objects `{"group", "items"}`, items worded as in the resume
- `education`: list of strings; `certifications`: list of strings
- `books`: objects `{"title", "author", "status"}` for exactly the books in the owner's notes, in that order; `status` is `read` or `reading`
- `built_with`: `{"text", "url"}`; `text` is one plain sentence of 12 to 30 words, naming jochi-loop, saying AI coding agents built this site through it and that each step had to pass an automated check. `url` is the jochi-loop repository

`plan/classes.json`: a list of `{"name", "purpose"}`, every CSS class the site will use (15 to 45). Two people will write the HTML and the CSS at the same time from this list without seeing each other's work, so each purpose must say what element it goes on and what it contains.

`plan/design.md`: the design brief for both. Cover the page outline, the nesting of the classes, layout at desktop (1440px) and mobile (390px), palette as hex values with contrast in mind, type scale, spacing, card and shadow treatment. Plain HTML and CSS with system fonts: no frameworks, web fonts, scripts, or external assets. It should look professional and restrained, with cards and soft shadows that make content easy to scan. The first screen must give a recruiter the name, title, availability, location, key facts, links, and resume download with no scrolling at 1440x900. Section order: hero, summary, experience, projects, skills, education, books. The `built_with` note is a clearly visible callout at the top of the projects section, before the project cards, and the footer repeats a short "Built with jochi-loop" link.

The site already exists and its look is approved. If a file you write is already there, make only the changes the sources, the prompts and the plan now require, and leave everything else as it is. The wording in `checks/approved-content.json` is final: `plan/content.json` must match it exactly.
