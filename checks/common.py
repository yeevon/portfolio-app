import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

PHONE = re.compile(r'(?<!\d)\(?\d{3}\)?[\s.-]*\d{3}[\s.-]\d{4}(?!\d)')
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}


def finish(findings):
    if findings:
        print(json.dumps(findings))
    raise SystemExit(1 if findings else 0)


def load_or_fail(owner, *paths):
    loaded = []
    for path in paths:
        try:
            text = Path(path).read_text(encoding='utf-8')
            loaded.append(json.loads(text) if path.endswith('.json') else text)
        except FileNotFoundError:
            finish([{'owner': owner, 'reason': f'{path} is missing'}])
        except ValueError as exc:
            finish([{'owner': owner, 'reason': f'{path} is not valid: {exc}'}])
    return loaded


def squash(text):
    """Compare wording only: ignore all whitespace, and typographic quote and dash variants."""
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"'), ('\u2013', '-'), ('\u2014', '-')):
        text = text.replace(a, b)
    return re.sub(r'\s+', '', text).lower()


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.elements, self.stack, self.text, self.section_text, self.problems = [], [], [], {}, []
        self.feed(text)
        self.close()
        self.problems += [f'<{tag}> is never closed' for tag, _ in self.stack if tag not in ('p', 'li')]

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.elements.append((tag, attrs))
        if tag not in VOID:
            self.stack.append((tag, attrs))

    def handle_startendtag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not any(open_tag == tag for open_tag, _ in self.stack):
            self.problems.append(f'</{tag}> closes nothing')
            return
        while self.stack[-1][0] != tag:
            self.problems.append(f'<{self.stack.pop()[0]}> is not closed before </{tag}>')
        self.stack.pop()

    def handle_data(self, data):
        if any(tag in ('script', 'style', 'title') for tag, _ in self.stack):
            return
        self.text.append(data)
        for _, attrs in self.stack:
            if attrs.get('id'):
                self.section_text.setdefault(attrs['id'], []).append(data)
