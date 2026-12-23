# Portfolio content

Read `source/resume.txt` and write `site/content.json`: the resume as structured data for a personal portfolio website.

Use exactly this shape (all keys required):

```json
{
  "name": "...",
  "headline": "...",
  "location": "...",
  "summary": "...",
  "contact": {"email": "...", "linkedin": "...", "github": "..."},
  "experience": [
    {"title": "...", "company": "...", "dates": "...", "location": "...", "highlights": ["...", "..."], "tags": ["..."]}
  ],
  "education": ["..."],
  "certifications": ["..."],
  "skills": [{"group": "...", "items": ["...", "..."]}]
}
```

Rules:

- Use only what the resume says. Do not invent employers, titles, dates, tools, numbers or claims. Copy employer names, titles and dates exactly as the resume writes them.
- Include every role under Experience, newest first. Keep the three most recent roles in full. Roles before 2017 are shown as one compact line each: title, company, dates, and an empty `highlights` list.
- Each highlight is one sentence taken or lightly shortened from a resume description or bullet, with work the candidate built or led first. Keep every number and percentage exactly as written.
- Every skill item must appear in the resume's Technical Skills section. Put Languages first and keep the list focused on core skills.
- The email, LinkedIn and GitHub addresses come from the resume's contact line. Leave the phone number out; this is a public website.
- Write the summary in first person, two to four sentences, from the resume summary.
- Valid JSON only, UTF-8, no comments.
