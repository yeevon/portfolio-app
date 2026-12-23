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


def main():
    findings = []

    def fail(check, reason, owner='build'):
        findings.append(dict(owner=owner, check=check, reason=reason))

    try:
        content = json.loads(read('site/content.json'))
        wanted = [content['name'], content['headline']] + [content['summary']] + content['education'] + content['certifications']
        for role in content['experience']:
            wanted += [role['title'], role['company'], role['dates']] + role['highlights']
        for group in content['skills']:
            wanted += [group['group']] + group['items']
        email, linkedin = content['contact']['email'], content['contact']['linkedin']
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
        if value.startswith(('#', 'mailto:')) or value == 'styles.css':
            continue
        if value.startswith(('http://', 'https://')) and norm(linkedin).split('linkedin.com')[-1].strip('/') in norm(value) and 'linkedin.com' in value:
            continue
        fail('external', f'<{tag} {key}="{value}"> is not allowed; only #anchors, mailto:, styles.css and the LinkedIn address')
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
    if '@media' not in css:
        fail('css', 'styles.css needs a responsive @media rule')
    if 'prefers-color-scheme' not in css:
        fail('css', 'styles.css needs dark mode support with prefers-color-scheme')
    if len(css.strip()) < 400:
        fail('css', 'styles.css is too short to be a real stylesheet')
    finish(findings[:12])


if __name__ == '__main__':
    main()
