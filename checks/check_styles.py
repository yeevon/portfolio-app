import re

from common import finish, load_or_fail

OWNER = 'styles'


def main():
    css, classes = load_or_fail(OWNER, 'site/styles.css', 'plan/classes.json')
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    problems = []
    if css.count('{') != css.count('}'):
        problems.append('Braces do not balance')
    if '@import' in css or '@font-face' in css or re.search(r'url\(\s*[\'"]?(https?:)?//', css):
        problems.append('No imports, web fonts, or external URLs')
    if re.search(r'\d[dsl]?vh\b', css):
        problems.append('Do not use vh units')
    problems += [f'{need} is missing' for need in ('box-shadow', '@media', ':focus-visible', 'prefers-reduced-motion')
                 if need not in css]
    missing = [c['name'] for c in classes if not re.search(r'\.' + re.escape(c['name']) + r'(?![\w-])', css)]
    if missing:
        problems.append(f'Classes from plan/classes.json without a style: {", ".join(missing)}')
    finish([{'owner': OWNER, 'reason': p} for p in problems])


main()
