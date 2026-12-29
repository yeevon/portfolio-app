import re

from common import PHONE, Page, finish, load_or_fail, squash

OWNER = 'page'
SECTIONS = ('summary', 'experience', 'projects', 'skills', 'education', 'books')
GLANCE = ('name', 'title', 'availability', 'location', 'facts', 'email', 'linkedin', 'github', 'resume')


def shown_strings(content):
    for key in ('name', 'title', 'availability', 'location', 'tagline', 'summary'):
        yield content[key]
    for fact in content['facts']:
        yield from (fact['value'], fact['label'])
    for job in content['experience']:
        yield from (job['role'], job['company'], job['dates'], *job['highlights'])
    for project in content['projects']:
        yield from (project['name'], project['description'], *project['tech'])
    for group in content['skills']:
        yield from (group['group'], *group['items'])
    yield from content['education']
    yield from content['certifications']
    for book in content['books']:
        yield from (book['title'], book['author'])
    yield content['built_with']['text']


def main():
    html, content, classes = load_or_fail(OWNER, 'site/index.html', 'plan/content.json', 'plan/classes.json')
    page = Page(html)
    problems = list(page.problems)
    elements = page.elements
    tags = [tag for tag, _ in elements]
    text = squash(''.join(page.text))
    problems += [f'Content is missing or reworded: {s!r}' for s in shown_strings(content) if squash(s) not in text]
    if PHONE.search(html):
        problems.append('The phone number must not appear')
    if tags.count('h1') != 1:
        problems.append(f'There must be one h1, not {tags.count("h1")}')
    problems += [f'<{t}> is missing' for t in ('title', 'header', 'nav', 'main', 'footer') if t not in tags]
    problems += [f'<{t}> is not allowed' for t in ('script', 'style', 'iframe') if t in tags]
    levels = [int(t[1]) for t in tags if re.fullmatch(r'h[1-6]', t)]
    if any(b > a + 1 for a, b in zip(levels, levels[1:])):
        problems.append('Heading levels skip a level')
    ids = [a['id'] for _, a in elements if a.get('id')]
    problems += [f'Duplicate id {i}' for i in sorted({i for i in ids if ids.count(i) > 1})]
    hrefs = [a.get('href') or '' for t, a in elements if t == 'a']
    for section in SECTIONS:
        if section not in ids:
            problems.append(f'Section #{section} is missing')
        if f'#{section}' not in hrefs:
            problems.append(f'Nothing links to #{section}')
    problems += [f'Link {h} points nowhere' for h in hrefs if h.startswith('#') and h[1:] not in ids]
    wanted = [content['links'][k] for k in ('email', 'linkedin', 'github')] + [p['url'] for p in content['projects']]
    problems += [f'Link to {url} is missing' for url in wanted if url not in hrefs]
    if not any(t == 'a' and a.get('href') == 'resume.pdf' and 'download' in a for t, a in elements):
        problems.append('The resume download link is missing')
    meta = {a.get('name') for t, a in elements if t == 'meta'}
    problems += [f'<meta name="{n}"> is missing' for n in ('viewport', 'description') if n not in meta]
    if not any(t == 'html' and a.get('lang') for t, a in elements):
        problems.append('<html> needs a lang')
    if not any(t == 'link' and a.get('href') == 'styles.css' for t, a in elements):
        problems.append('styles.css is not linked')
    for tag, attrs in elements:
        if 'style' in attrs:
            problems.append(f'Inline style on <{tag}>')
        asset = attrs.get('src') or (attrs.get('href') if tag == 'link' else '') or ''
        if re.match(r'(https?:)?//', asset):
            problems.append(f'External asset {asset}')
    allowed = {c['name'] for c in classes}
    used = {name for _, a in elements for name in (a.get('class') or '').split()}
    if used - allowed:
        problems.append(f'Classes not in plan/classes.json: {", ".join(sorted(used - allowed))}')
    marks = [a['data-glance'] for _, a in elements if 'data-glance' in a]
    problems += [f'data-glance="{g}" must appear once, not {marks.count(g)} times' for g in GLANCE if marks.count(g) != 1]
    if 'sample' in ''.join(page.section_text.get('books', [])).lower():
        problems.append('The books are real entries; do not call them samples')
    shown = squash(''.join(page.section_text.get('books', [])))
    if shown.count(squash('Reading now')) != sum(b['status'] == 'reading' for b in content['books']):
        problems.append('Show "Reading now" for each book with status reading, and only those')
    built = content['built_with']
    if squash(built['text']) not in squash(''.join(page.section_text.get('built-with', []))):
        problems.append('#built-with must show the built_with text')
    if squash(built['text']) not in squash(''.join(page.section_text.get('projects', []))):
        problems.append('#built-with must be inside #projects')
    callout = re.search(r'<(\w+)[^>]*\bid="built-with"[^>]*>(.*?)</\1>', html, re.S)
    links = re.findall(r'<a\b[^>]*>(.*?)</a>', callout[2], re.S) if callout else []
    if [link.strip() for link in links] != ['jochi-loop']:
        problems.append('In #built-with, only the word "jochi-loop" must be a link, not the whole sentence')
    if hrefs.count(built['url']) < 3:
        problems.append(f'{built["url"]} must be linked from the callout, its project card and the footer')
    finish([{'owner': OWNER, 'reason': p} for p in problems])


main()
