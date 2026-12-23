# Review the portfolio page

Read `site/index.html` and `site/styles.css` (and `prompts/build.md` for the design direction they were built to). Judge them as the page a visitor would see, and write `reviews/build.json`.

Report only defects that clearly break the design direction or make the page look broken, and that the builder can fix by editing `index.html` or `styles.css`. Look for, in this order:

1. CSS that targets elements, classes or ids that the HTML does not contain, so a style never applies.
2. Elements that are not inside the shared content column, so left edges do not line up (for example the header or headline outside the column).
3. Missing design direction items: no accent color or custom properties, skills still plain bullet lists instead of chips, no border or card between roles, no print rule, no focus style on links.
4. Spacing or sizes far outside the direction (for example section gaps larger than about 4rem, a headline as large as the name).
5. Text or background colors that would be hard to read in light or dark mode.

Do not report taste, wording, or anything about the content text. Report at most 3 defects, the most important first. An empty list is correct when nothing breaks the direction.

Write JSON of exactly this shape and nothing else in the file:

```json
{"findings": [{"reason": "what is wrong and where, in one or two sentences, naming the selector or element"}]}
```
