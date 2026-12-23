"""Check site/index.html and site/styles.css against site/content.json."""
import html
import json
import re
from html.parser import HTMLParser

from common import PHONE, finish, norm, read

SECTIONS = ['about', 'experience', 'skills', 'education', 'contact']


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags, self.text, self.h1, self.links, self.ids, self.skip = [], [], [], [], [], 0
        self.open_h1 = False
        self.title = ''
        self.in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append((tag, a))
        if a.get('id'):
            self.ids.append(a['id'])
        for key in ('href', 'src'):
            if key in a:
                self.links.append((tag, key, a[key] or ''))
        self.open_h1 = tag == 'h1'
        self.in_title = tag == 'title'
        self.skip += tag in ('style', 'script')

    def handle_endtag(self, tag):
        self.open_h1 = self.open_h1 and tag != 'h1'
        self.in_title = self.in_title and tag != 'title'
        self.skip -= tag in ('style', 'script') and self.skip > 0

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        elif not self.skip:
            self.text.append(data)
            if self.open_h1:
                self.h1.append(data)


def layout(page, names, css, fail):
    """Structure and styling rules from the design direction that a script can verify."""
    for tag in ('header', 'main', 'footer'):
        if tag not in names:
            fail('layout', f'Add a <{tag}> element')
    if 'header' in names and 'h1' in names and names.index('header') > names.index('h1'):
        fail('layout', 'The <h1> must be inside the <header>')
    if 'nav' in names and 'ul' not in names[names.index('nav'):names.index('nav') + 4]:
        fail('layout', 'The <nav> must hold a <ul> of links')
    levels = [int(t[1]) for t in names if re.fullmatch(r'h[1-6]', t)]
    for before, after in zip(levels, levels[1:]):
        if after > before + 1:
            fail('headings', f'Heading levels must not skip: an h{after} follows an h{before}')
            break
    if 'h2' not in names or names.count('h2') < 4:
        fail('headings', 'Each content section needs its own <h2>')
    classes = {c for _, a in page.tags for c in (a.get('class') or '').split()}
    ids = set(page.ids)
    present = set(names)
    dead = []
    stripped = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    for block in re.findall(r'([^{}]+)\{', stripped):
        if block.strip().startswith('@'):
            continue
        for selector in block.split(','):
            for kind, name in re.findall(r'([.#]?)([A-Za-z][\w-]*)', re.sub(r'::?[\w-]+(\([^)]*\))?|\[[^\]]*\]', '', selector)):
                if (kind == '.' and name not in classes) or (kind == '#' and name not in ids) or (kind == '' and name not in present and name not in ('root', 'html') and re.search(r'[\s>+~]', selector.strip())):
                    dead.append(selector.strip())
                    break
    if dead:
        fail('dead-css', f'These CSS selectors match nothing in index.html: {", ".join(sorted(set(dead))[:5])}')
    if not re.search(r':root\s*\{[^}]*--[\w-]+\s*:', stripped) or 'var(--' not in stripped:
        fail('css', 'Define colors and spacing as custom properties in :root and use them with var(--...)')
    if not re.search(r'@media[^{]*print', stripped):
        fail('css', 'Add an @media print rule')
    if ':focus' not in stripped:
        fail('css', 'Links need a visible :focus or :focus-visible style')


def main():
    findings = []

    def fail(check, reason, owner='build'):
        findings.append(dict(owner=owner, check=check, reason=reason))

    try:
        content = json.loads(read('site/content.json'))
        wanted = [content['name'], content['headline']] + [content['summary']] + content['education'] + content['certifications']
        for role in content['experience']:
            wanted += [role['title'], role['company'], role['dates']] + role['highlights']
            if role.get('location'):
                wanted.append(role['location'])
            wanted += role.get('tags', [])
        for group in content['skills']:
            wanted += [group['group']] + group['items']
        email, linkedin = content['contact']['email'], content['contact']['linkedin']
        github = content['contact'].get('github', '')
    except (OSError, ValueError, KeyError, TypeError) as exc:
        fail('content', f'site/content.json is unusable ({exc}); fix it first', owner='content')
        finish(findings)
    try:
        source, css = read('site/index.html'), read('site/styles.css')
    except OSError as exc:
        fail('files', f'Missing file: {exc.filename}')
        finish(findings)
    page = Page()
    page.feed(source)
    names = [t for t, _ in page.tags]
    attrs = lambda tag: [a for t, a in page.tags if t == tag]
    if 'lang' not in (attrs('html') or [{}])[0] or not (attrs('html') or [{}])[0].get('lang'):
        fail('html', '<html> needs a lang attribute, e.g. lang="en"')
    if not page.title.strip():
        fail('html', 'Add a non-empty <title>')
    if not any(a.get('name') == 'viewport' for a in attrs('meta')):
        fail('html', 'Add <meta name="viewport" content="width=device-width, initial-scale=1">')
    if not any(a.get('rel') == 'stylesheet' and a.get('href') == 'styles.css' for a in attrs('link')):
        fail('html', 'Link the stylesheet with <link rel="stylesheet" href="styles.css">')
    if names.count('h1') != 1 or norm(''.join(page.h1)) != norm(content['name']):
        fail('html', f'Exactly one <h1> is required and it must hold the name {content["name"]!r}')
    if 'nav' not in names:
        fail('html', 'Add a <nav> with links to the sections')
    for section in SECTIONS:
        if section not in page.ids:
            fail('sections', f'Missing section id="{section}"')
        if not any(a.get('href') == '#' + section for a in attrs('a')):
            fail('sections', f'Missing nav link href="#{section}"')
    if 'script' in names:
        fail('external', 'No <script> elements: the page must be plain HTML and CSS')
    for tag, key, value in page.links:
        if value.startswith(('#', 'mailto:')) or value in ('styles.css', 'favicon.svg', 'resume.pdf'):
            continue
        if value.startswith(('http://', 'https://')) and norm(linkedin).split('linkedin.com')[-1].strip('/') in norm(value) and 'linkedin.com' in value:
            continue
        if github and value.startswith(('http://', 'https://')) and norm(github).strip('/') in norm(value) and 'github.com' in value:
            continue
        fail('external', f'<{tag} {key}="{value}"> is not allowed; only #anchors, mailto:, styles.css, favicon.svg, resume.pdf, the LinkedIn address and the GitHub address')
    if re.search(r'https?://|@import|url\(', css):
        fail('external', 'styles.css must not load anything external (no http, @import or url())')
    shown = norm(html.unescape(' '.join(page.text)))
    missing = [w for w in wanted if norm(w) not in shown]
    for w in missing[:8]:
        fail('content-shown', f'Text from content.json is missing or changed on the page: {w[:90]!r}')
    if len(missing) > 8:
        fail('content-shown', f'{len(missing) - 8} more items from content.json are missing or changed')
    if email not in source:
        fail('contact', f'The email address {email} must appear on the page')
    if PHONE.search(shown):
        fail('privacy', 'Remove the phone number from the page')
    allowed = read('source/resume.txt') + ' 2026'
    extra = sorted({n for n in re.findall(r'\d[\d,.]*\+?%?', shown) if n.rstrip('.,') not in allowed})
    if extra:
        fail('facts', f'Numbers on the page that are not in the resume: {", ".join(extra[:6])}')
    layout(page, names, css, fail)
    if '@media' not in css:
        fail('css', 'styles.css needs a responsive @media rule')
    if 'prefers-color-scheme' not in css:
        fail('css', 'styles.css needs dark mode support with prefers-color-scheme')
    if len(css.strip()) < 400:
        fail('css', 'styles.css is too short to be a real stylesheet')
    finish(findings[:12])


if __name__ == '__main__':
    main()
