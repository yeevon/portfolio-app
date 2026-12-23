# Portfolio content

Read `source/resume.txt` and write `site/content.json`: the resume as structured data for a personal portfolio website.

Use exactly this shape (all keys required):

```json
{
  "name": "...",
  "headline": "...",
  "location": "...",
  "summary": "...",
  "contact": {"email": "...", "linkedin": "..."},
  "experience": [
    {"title": "...", "company": "...", "dates": "...", "highlights": ["...", "..."]}
  ],
  "education": ["..."],
  "certifications": ["..."],
  "skills": [{"group": "...", "items": ["...", "..."]}]
}
```

Rules:

- Use only what the resume says. Do not invent employers, titles, dates, tools, numbers or claims. Copy employer names, titles and dates exactly as the resume writes them.
- Include every role under Experience, newest first, including the roles in the "Earlier:" line (give those one highlight that states the role and employer).
- Each highlight is one sentence taken or lightly shortened from a resume bullet. Keep every number and percentage exactly as written.
- Every skill item must appear in the resume's Technical Skills section. Group them as the resume does.
- The email and LinkedIn address come from the resume's contact line. Leave the phone number out; this is a public website.
- Write the summary in first person, two to four sentences, from the resume summary.
- Valid JSON only, UTF-8, no comments.
